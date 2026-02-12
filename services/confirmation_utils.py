def is_confirmation(text: str) -> bool:
    confirmations = [
        "sí", "si", "correcto", "exacto",
        "de acuerdo", "ok", "dale", "muéstrame"
    ]

    text = text.lower()

    return any(c in text for c in confirmations)
