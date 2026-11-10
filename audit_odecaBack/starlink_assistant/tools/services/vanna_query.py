from starlink_assistant.core.vanna_client import get_vanna_client
from starlink_assistant.tools.services.schema_loader import DOMAIN_TABLES
from assistant_ai.tools.services.sql_policy import validate_domain_sql


def execute_text_to_sql(question: str, domain: str) -> dict:

    """
        Génère la requête SQL avec Groq,
        l'exécute sur la base de données et renvoie le résultat.
    """

    try:
        client = get_vanna_client(domain)
        sql_query = client.generate_sql(question=question)
        sql_query = validate_domain_sql(sql_query, DOMAIN_TABLES[domain])
        
        df = client.run_sql(sql=sql_query)
        
        return {
            "status": "success",
            "sql": sql_query,
            "data": df.to_dict(orient="records") if df is not None else []
        }
    
    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }