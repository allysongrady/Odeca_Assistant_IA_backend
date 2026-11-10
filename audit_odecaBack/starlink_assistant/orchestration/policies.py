MAX_MESSAGE_LENGTH = 10_000


def validate_message(message: str) -> str:
    normalized = message.strip()

    if not normalized:
        raise ValueError("Le message ne peut pas être vide.")

    if len(normalized) > MAX_MESSAGE_LENGTH:
        raise ValueError("Le message dépasse la longueur autorisée.")

    return normalized