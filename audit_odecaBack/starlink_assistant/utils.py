import re
import sqlglot
from sqlglot import exp


def normalize_all_text_filters(sql: str) -> str:

    """
        Transforme automatiquement toute comparaison texte (col = 'val' ou col ILIKE '%val%')
        en recherche insensible aux espaces et à la casse, quelle que soit la colonne.
    """

    pattern = re.compile(
        r"""((?:\b[a-zA-Z_][a-zA-Z0-9_]*\.)?"?[a-zA-Z_][a-zA-Z0-9_]*"?)\s*(?:I?LIKE|=)\s*'([^']*)'""",
        re.IGNORECASE,
    )

    def replacer(match: re.Match) -> str:
        col = match.group(1)
        val = match.group(2).strip("%")
        if not val:
            return match.group(0)
        return f"REPLACE(COALESCE({col}::text, ''), ' ', '') ILIKE REPLACE('%{val}%', ' ', '')"

    return pattern.sub(replacer, sql)


def extract_tables_from_sql(sql_query: str) -> set[str]:
    parsed = sqlglot.parse_one(sql_query, read="postgres")

    cte_names = {cte.alias_or_name.lower() for cte in parsed.find_all(exp.CTE)}

    tables = {
        table.name.lower()
        for table in parsed.find_all(exp.Table)
        if table.name and table.name.lower() not in cte_names
    }
    return tables
