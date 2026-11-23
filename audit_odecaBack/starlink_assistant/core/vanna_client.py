import time
import pandas as pd
from functools import lru_cache
from importlib import import_module
from pathlib import Path
from random import sample

from django.conf import settings
from vanna.chromadb.chromadb_vector import ChromaDB_VectorStore
from vanna.base import VannaBase
from groq import Groq, RateLimitError

from starlink_assistant.core.sql_permissions import (
    check_sql_permissions,
    current_assistant_user,
)

from starlink_assistant.tools.services.schema_loader import (
    DOMAIN_SCHEMAS,
    DOMAIN_TABLES
)


class PermissionDeniedSQLError(PermissionError):
    """
        Levée quand l'utilisateur n'a pas la permission Django sur une table SQL.
    """

@lru_cache(maxsize=1)
def _get_supported_questions() -> tuple[str, ...]:
    questions = []
    for domain in DOMAIN_TABLES:
        try:
            examples_module = import_module(
                f"starlink_assistant.tools.services.vanna_examples.{domain}"
            )
        except ModuleNotFoundError:
            continue
        questions.extend(
            example["question"]
            for example in examples_module.EXAMPLES
            if isinstance(example.get("question"), str)
        )
    return tuple(dict.fromkeys(questions))

def get_refusal_message() -> str:
    return (
        "Je n'ai pas trouvé d'information correspondant à votre demande dans les données "
        "Starlink. Vous pouvez reformuler votre question ou me demander "
        "des informations sur les factures, clients, stock, installations ou tickets de support."
    )


class VannaGroq(ChromaDB_VectorStore, VannaBase):
    def __init__(self, config=None):
        if config is None:
            config = {}
        ChromaDB_VectorStore.__init__(self, config=config)
        VannaBase.__init__(self, config=config)
        
        self.client = Groq(api_key=settings.GROQ_API_KEY)
        self.model = config.get("model", settings.GROQ_MODEL)

    def system_message(self, message: str) -> dict:
        return {"role": "system", "content": message}

    def user_message(self, message: str) -> dict:
        return {"role": "user", "content": message}

    def assistant_message(self, message: str) -> dict:
        return {"role": "assistant", "content": message}

    def generate_sql(self, question: str, **kwargs) -> str:

        """
            Surcharge de la génération SQL pour forcer un refus strict si le LLM
            tente de faire du texte conversationnel ou hors-sujet.
        """

        sql = super().generate_sql(question=question, **kwargs)
        
        if not sql or not isinstance(sql, str):
            return get_refusal_message()

        cleaned_sql = sql.strip().lower()

        if not (cleaned_sql.startswith("select") or cleaned_sql.startswith("with")):
            return get_refusal_message()

        return sql

    def run_sql(self, sql: str, **kwargs) -> pd.DataFrame:
        user = current_assistant_user.get()
        allowed, error_msg = check_sql_permissions(user, sql)
        
        if not allowed:
            raise PermissionDeniedSQLError(error_msg)

        return super().run_sql(sql, **kwargs)

    def submit_prompt(self, prompt, **kwargs) -> str:
        refusal_message = get_refusal_message()

        schema_context = (
            "\n\n[SCHÉMA POSTGRESQL EXACT — TOUTES LES TABLES SONT DANS LE SCHÉMA \"starlink\"] :\n"
            "1. \"starlink\".\"starlink_client\" (id, code, code_new, nom, telephone, email, nif, adresse, personne_contact, is_active, type_client, nature_client_id)\n"
            "   - Note : dans starlink_client, l'identifiant métier s'appelle 'code' (ou 'code_new'), PAS 'code_client'.\n"
            "2. \"starlink\".\"starlink_client_kit_abonnement\" (id, client_id, code_client, kit_number, device_id, service_line, site, statut, statut_abonnement, periode, date_insertion, type_kit_id, type_abonnement_id)\n"
            "   - FK : client_id -> starlink_client.id | type_kit_id -> starlink_type_kit.id | type_abonnement_id -> starlink_type_abonnement.id\n"
            "3. \"starlink\".\"starlink_type_kit\" (id, nom, description, prix, htva, tva, ttc)\n"
            "4. \"starlink\".\"starlink_type_abonnement\" (id, description, prix_htva, tva, prix_ttc, prix_bif)\n"
            "5. \"starlink\".\"starlink_facture\" (id, num_facture, client_id, code_client, nom_client, montant, montant_payer, date_insertion, date_paiement, date_echeance, statut_id, type_facture_id, abonnement_id, is_integre_obr)\n"
            "   - FK : client_id -> starlink_client.id | statut_id -> starlink_facture_statut.id | type_facture_id -> starlink_facture_type.id\n"
            "6. \"starlink\".\"starlink_facture_statut\" (id, description) et \"starlink\".\"starlink_facture_type\" (id, description)\n"
            "7. \"starlink\".\"starlink_abonnement_paiement\" (id, client_id, code_client, montant, date_insertion, num_facture, source, commentaire, facture_id, client_kit_abonnement_id, statut_validation_paiement_id, recouvrement_id)\n"
            "   - FK : client_id -> starlink_client.id | facture_id -> starlink_facture.id | statut_validation_paiement_id -> starlink_statut_validation_paiement.id\n"
            "8. \"starlink\".\"starlink_statut_validation_paiement\" (id, description)\n"
            "9. \"starlink\".\"starlink_recouvrement\" (id, client_id, code, nom, mois, periode, montant_du, montant_paye, date_paiement, montant_rembourse, date_remboursement, type_recouvrement_id)\n"
            "   - FK : client_id -> starlink_client.id | type_recouvrement_id -> starlink_type_recouvrement.id\n"
            "10. \"starlink\".\"starlink_declaration\" (id, sujet, date_creation, client_id, declaration_statut_id) et \"starlink\".\"starlink_declaration_statut\" (id, description)\n"
            "- RÈGLE DE RECHERCHE PAR CODE : Pour chercher un client par code (ex: CLI-ISP-MBX-00134), filtre toujours avec ILIKE '%<code_partiel>%' (ex: c.code ILIKE '%CLI-ISP-MBX-00134%' OR c.code_new ILIKE '%CLI-ISP-MBX-00134%').\n"
        )

        strict_guardrail = (
            schema_context
            + "\n\n[RÈGLE ABSOLUE ET STRICTE] :\n"
            "Tu es un générateur de requêtes SQL PostgreSQL en lecture seule dédié aux données Starlink.\n"
            "- Génère UNIQUEMENT une requête SQL valide (commençant par SELECT ou WITH) correspondant à la question, sans blocs Markdown (```sql), sans explication, sans texte d'introduction ni de conclusion.\n"
            "- Respecte exactement les noms de tables et de colonnes fournis dans le schéma.\n"
            "- Qualifie toujours chaque table avec son schéma exact tel qu'indiqué dans le contexte : \"starlink\" pour les tables Starlink (ex: \"starlink\".\"starlink_client\") et \"public\" pour les tables système (ex: \"public\".\"syst_provinces\", \"public\".\"syst_communes\").\n"
            "- Entoure toujours les identifiants en majuscules de guillemets doubles (ex: \"PROVINCE_ID\", \"PROVINCE_NAME\", \"COMMUNE_ID\").\n"
            "- N'invente jamais de table ni de colonne absente du schéma. Pour les jointures, utilise les relations listées dans 'Database foreign keys', les exemples fournis, ou les clés étrangères standard du schéma (ex: client_id = starlink_client.id, statut_id = starlink_facture_statut.id, type_abonnement_id = starlink_type_abonnement.id, type_kit_id = starlink_type_kit.id).\n"
            "- RÈGLE MÉTIER PAIEMENTS (CRITIQUE) : Dans \"starlink\".\"starlink_facture\", les colonnes 'montant_payer' et 'date_paiement' ne reflètent pas les paiements encaissés. Les paiements réels sont enregistrés UNIQUEMENT dans \"starlink\".\"starlink_abonnement_paiement\" (colonne 'montant'). Pour lister les clients qui ont payé, ceux qui n'ont pas payé, ou calculer le montant payé, interroge toujours \"starlink\".\"starlink_abonnement_paiement\" (COALESCE(p.montant, 0) > 0).\n"
            "- RÈGLE UNIVERSELLE DE RECHERCHE TEXTE (ESPACES & CASSE) : Sur TOUTE colonne de type texte (nom, description, libellé, site, adresse, province, commune, statut, type, etc.), n'utilise JAMAIS '=' ni un simple ILIKE brut. "
            "- Applique systématiquement REPLACE(COALESCE(colonne::text, ''), ' ', '') ILIKE REPLACE('%valeur%', ' ', '') afin que la recherche soit toujours insensible à la casse et aux espaces.\n"
            "- RÈGLE IDENTIFIANTS CLIENTS & ENTITÉS : Lorsqu'on recherche un client par code (ex: 'CLI-ISP-MBX-00134' ou 'CLI0000-MBX'), filtre systématiquement sur (c.code ILIKE '%...%' OR c.code_new ILIKE '%...%'). Utilise '=' pour les IDs numériques entiers et 'ILIKE' avec '%' pour les codes, numéros de facture, numéros de kit ou noms.\n"
            "- Ne refuse JAMAIS une question portant sur une entité présente dans le schéma (client, facture, paiement, kit, abonnement, installation, ticket, déclaration). Génère le SELECT correspondant.\n"
            "- Interdiction absolue de générer INSERT, UPDATE, DELETE, DROP, ALTER ou TRUNCATE.\n"
            "- Si et seulement si la question porte sur un domaine totalement étranger aux tables fournies (ex: stock Nyakiriza, météo, culture générale) ou exige une donnée inexistante dans le schéma, ne génère AUCUN SQL et réponds STRICTEMENT avec la phrase exacte :\n"
            f'"{refusal_message}"'
        )

        if isinstance(prompt, list):
            for message in prompt:
                if message.get("role") == "system":
                    message["content"] += strict_guardrail
                    break
            else:
                prompt.insert(0, {"role": "system", "content": strict_guardrail})

        max_retries = 4
        for attempt in range(max_retries):
            try:
                chat_completion = self.client.chat.completions.create(
                    model=self.model,
                    messages=prompt,
                    temperature=0,
                )
                return chat_completion.choices[0].message.content
            except RateLimitError as e:
                if attempt == max_retries - 1:
                    raise

                wait_seconds = 2.0 * (attempt + 1)
                time.sleep(wait_seconds)


def init_vanna(domain: str):
    groq_api_key = settings.GROQ_API_KEY
    
    if not groq_api_key:
        raise ValueError("GROQ_API_KEY n'est pas définie dans les settings Django")

    if domain not in DOMAIN_TABLES:
        raise ValueError(f"Domaine Vanna inconnu : {domain}")

    chroma_path = Path(settings.CHROMA_DB_PATH)
    if not chroma_path.is_absolute():
        chroma_path = settings.BASE_DIR / chroma_path
    domain_path = chroma_path / domain
    domain_path.mkdir(parents=True, exist_ok=True)

    vn = VannaGroq(config={
        'api_key': groq_api_key,
        'model': settings.GROQ_MODEL,
        'path': str(domain_path),
        'n_results_sql': 3,
        'n_results_ddl': 3,
        'n_results_documentation': len(DOMAIN_TABLES[domain]),
    })

    search_path = ",".join(dict.fromkeys((*DOMAIN_SCHEMAS[domain], "public")))
    vn.connect_to_postgres(
        host=settings.DB_HOST,
        dbname=settings.DB_NAME,
        user=settings.DB_USER,
        password=settings.DB_PASSWORD,
        port=int(settings.DB_PORT),
        options=f"-c search_path={search_path}"
    )
    
    return vn


@lru_cache(maxsize=len(DOMAIN_TABLES))
def get_vanna_client(domain: str):
    return init_vanna(domain)
