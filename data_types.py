def hide_credit_card(card_number: str) -> str:
    cleaned = card_number.replace(" ", "").replace("-", "")
    if len(cleaned) <= 4:
        return cleaned
    return "*" * (len(cleaned) - 4) + cleaned[-4:]
