import re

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