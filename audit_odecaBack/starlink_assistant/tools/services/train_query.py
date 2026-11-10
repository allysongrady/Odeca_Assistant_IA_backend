import re

from starlink_assistant.tools.services.schema_loader import DOMAIN_TABLES, get_database_schema

from starlink_assistant.tools.starlink.facture_queries import (
    get_starlink_facture,
    get_starlink_facture_kit,
    get_starlink_facture_type,
    get_starlink_facture_extension,
    get_starlink_facture_autrefrais,
    get_starlink_facture_accessoire,
    get_starlink_facture_abbonement
)


def _remove_out_of_domain_schema_documents(client, domain: str) -> None:
    collection = client.documentation_collection
    stored = collection.get(include=["documents"])
    allowed_tables = DOMAIN_TABLES[domain]

    for document_id, document in zip(stored["ids"], stored["documents"]):
        if not document or not document.startswith("Table: "):
            continue

        if "\nColumns:\n" not in document:
            continue

        table_names = set(re.findall(r"^Table: (\S+)", document, re.MULTILINE))
        if len(table_names) > 1 or table_names - allowed_tables:
            client.remove_training_data(id=document_id)


def train_vanna_with_schema(client_factory=None):
    if client_factory is None:
        from starlink_assistant.core.vanna_client import get_vanna_client

        client_factory = get_vanna_client

    print("Début de l'entraînement de Vanna par domaine...")

    for domain in DOMAIN_TABLES:
        client = client_factory(domain)
        schemas = get_database_schema(domain)
        _remove_out_of_domain_schema_documents(client, domain)
        for schema in schemas:
            client.train(documentation=schema)

        training_queries = []
        if domain == "facture":
            training_queries.extend(get_starlink_facture())
            training_queries.extend(get_starlink_facture_kit())
            training_queries.extend(get_starlink_facture_type())
            training_queries.extend(get_starlink_facture_extension())
            training_queries.extend(get_starlink_facture_autrefrais())
            training_queries.extend(get_starlink_facture_accessoire())
            training_queries.extend(get_starlink_facture_abbonement())

        print(f"{domain}: {len(training_queries)} exemples")
        success_count = 0
        error_count = 0

        for item in training_queries:
            question = item["question"]
            try:
                sql_query = item.get("sql")
                if sql_query is None:
                    sql_query = str(item["queryset"].query)
                if not sql_query.endswith(";"):
                    sql_query += ";"

                client.train(question=question, sql=sql_query)
                success_count += 1
            except Exception as exc:
                print(f"[Erreur] {domain}, question '{question}': {exc}")
                error_count += 1

        print(f"{domain}: {success_count} réussites, {error_count} erreurs.")