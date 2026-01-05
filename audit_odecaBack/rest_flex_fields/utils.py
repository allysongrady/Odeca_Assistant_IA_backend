from collections.abc import Iterable

from rest_flex_fields import EXPAND_PARAM, FIELDS_PARAM, OMIT_PARAM, WILDCARD_VALUES


def is_expanded(request, field: str) -> bool:
    """ 
    Examine l'objet request pour retourner un booléen indiquant
    si le champ passé est expandé.
    """
    expand_value = request.query_params.get(EXPAND_PARAM)
    expand_fields = []

    if expand_value:
        for f in expand_value.split(","):
            expand_fields.extend([_ for _ in f.split(".")])

    return any(field for field in expand_fields if field in WILDCARD_VALUES) or field in expand_fields


def is_included(request, field: str) -> bool:
    """ 
    Examine l'objet request pour retourner un booléen indiquant
    si le champ passé est inclus, soit parce que `fields` est défini
    et qu'il en fait partie, soit parce que `omit` est défini et
    qu'il n'en fait pas partie.
    """
    sparse_value = request.query_params.get(FIELDS_PARAM)
    omit_value = request.query_params.get(OMIT_PARAM)
    sparse_fields, omit_fields = [], []

    if sparse_value:
        for f in sparse_value.split(","):
            sparse_fields.extend([_ for _ in f.split(".")])

    if omit_value:
        for f in omit_value.split(","):
            omit_fields.extend([_ for _ in f.split(".")])

    if len(sparse_fields) > 0 and field not in sparse_fields:
        return False

    if len(omit_fields) > 0 and field in omit_fields:
        return False

    return True


def split_levels(fields):
    """
    Convertit la notation pointée telle que ['a', 'a.b', 'a.d', 'c'] en
    champs de niveau actuel ['a', 'c'] et champs de niveau suivant
    {'a': ['b', 'd']}.
    """
    first_level_fields = []
    next_level_fields = {}

    if not fields:
        return first_level_fields, next_level_fields

    assert isinstance(
        fields, Iterable
    ), "`fields` doit être itérable (ex: list, tuple, ou generator)"

    if isinstance(fields, str):
        fields = [a.strip() for a in fields.split(",") if a.strip()]
    for e in fields:
        if "." in e:
            first_level, next_level = e.split(".", 1)
            first_level_fields.append(first_level)
            next_level_fields.setdefault(first_level, []).append(next_level)
        else:
            first_level_fields.append(e)

    first_level_fields = list(set(first_level_fields))
    return first_level_fields, next_level_fields