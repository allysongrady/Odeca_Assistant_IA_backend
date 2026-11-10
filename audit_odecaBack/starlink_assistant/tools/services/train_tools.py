from importlib import import_module

from starlink_assistant.core.vanna_client import get_vanna_client
from starlink_assistant.tools.services.schema_loader import (
    DOMAIN_TABLES,
    get_database_schema,
)


def training_tools():
    for domain in DOMAIN_TABLES:
        print(f"Début de l'entraînement automatique - Domaine : '{domain}'")

        try:
            schema_parts = get_database_schema(domain)
            vn = get_vanna_client(domain)
        except Exception as exc:
            print(f"Erreur de préparation du domaine '{domain}' : {exc}")
            continue

        for item in vn.get_training_data().itertuples():
            is_sql_example = item.training_data_type == "sql"
            is_schema_document = (
                item.training_data_type == "documentation"
                and isinstance(item.content, str)
                and item.content.startswith("Table: ")
            )
            if is_sql_example or is_schema_document:
                vn.remove_training_data(id=item.id)

        for table_schema in schema_parts:
            print(f"   -> Entraînement sur : {table_schema.splitlines()[0]}...")
            vn.train(documentation=table_schema)

        examples_module = import_module(
            f"starlink_assistant.tools.services.vanna_examples.{domain}"
        )
        for example in examples_module.EXAMPLES:
            vn.train(question=example["question"], sql=example["sql"])

        print(f"   -> {len(examples_module.EXAMPLES)} exemples ajoutés.")
        print(f"Entraînement du domaine '{domain}' terminé avec succès !\n")

    print("Tous les domaines ont été entraînés avec succès !")
