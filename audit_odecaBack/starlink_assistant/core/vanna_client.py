from functools import lru_cache
from importlib import import_module
from pathlib import Path
from random import sample

from django.conf import settings
from vanna.chromadb.chromadb_vector import ChromaDB_VectorStore
from vanna.base import VannaBase
from groq import Groq

from starlink_assistant.tools.services.schema_loader import DOMAIN_SCHEMAS, DOMAIN_TABLES

@lru_cache(maxsize=1)
def _get_supported_questions() -> tuple[str, ...]:
    questions = []
    for domain in DOMAIN_TABLES:
        try:
            examples_module = import_module(
                f"starlink_assistant.tools.services.vanna_examples.{domain}"
            )
        except ModuleNotFoundError:
            # Domaine sans module d'exemples : on l'ignore pour la liste des exemples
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

    def submit_prompt(self, prompt, **kwargs) -> str:
        refusal_message = get_refusal_message()

        strict_guardrail = (
            "\n\n[RÈGLE ABSOLUE ET STRICTE] :\n"

            "Tu es un générateur de requêtes SQL PostgreSQL dédié aux données Starlink.\n"
            "- Génère UNIQUEMENT une requête SQL (commençant par SELECT ou WITH) correspondant à la question.\n"
            "- Ne donne AUCUNE explication, AUCUN texte d'introduction ni de conclusion.\n"
            "- Respecte exactement les noms de tables et de colonnes fournis dans le schéma.\n"
            "- Les identifiants en majuscules doivent être entourés de guillemets doubles, par exemple \"PROVINCE_ID\".\n"
            "- N'invente jamais de colonne ni de jointure. Utilise uniquement les relations listées dans 'Database foreign keys'.\n"
            "- Respecte le schéma indiqué pour le domaine demandé et qualifie les tables avec leur schéma.\n"
            "- Lorsque l'utilisateur demande les informations ou les détails d'un client (ou d'une autre entité du schéma) "
            "à partir de son ID, code ou nom (ex: 'client 12', 'ID 12'), ne refuse PAS : génère un SELECT sur la table "
            "correspondante en filtrant sur sa colonne d'identifiant (clé primaire ou code métier) définie dans le schéma, "
            "en respectant son type (entier ou chaîne de caractères entre guillemets simples).\n"
            "- Si la question nécessite une table, une colonne ou une relation absente du schéma, refuse au lieu de deviner.\n"
            f'- Dans ce cas, réponds exactement : "{refusal_message}"\n'
            "- Si la question est hors des domaines Starlink, tu NE DOIS PAS générer de SQL "
            "ni de texte conversationnel. Réponds STRICTEMENT avec la phrase exacte :\n"
            f'"{refusal_message}"'
        )

        if isinstance(prompt, list):
            for message in prompt:
                if message.get("role") == "system":
                    message["content"] += strict_guardrail
                    break
            else:
                prompt.insert(0, {"role": "system", "content": strict_guardrail})

        chat_completion = self.client.chat.completions.create(
            messages=prompt,
            model=self.model,
        )
        return chat_completion.choices[0].message.content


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
