def mask_card(number):
    # leave only last four digits visible
    digits = "".join(number.split())
    masked = "*" * 12 + digits[-4:]
    return f"{masked[:4]} {masked[4:8]} {masked[8:12]} {masked[12:]}"