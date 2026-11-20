def hide_credit_card(card_number: str) -> str:
    cleaned = card_number.replace(" ", "").replace("-", "")
    if len(cleaned) <= 4:
        return cleaned
    return "*" * (len(cleaned) - 4) + cleaned[-4:]


def apartament_pin(room_number:int,name:str,floor:int):
    pin=str(name.upper())+str(room_number)+str(floor)
    return pin
#What happens if you add str data types together
#Suppose room_number=4085 and floor=5
#Will room_number+floor be equal to 4090 or 40855?

