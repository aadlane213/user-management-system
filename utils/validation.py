from datetime import datetime

def validate_user(user):
    errors = []

    # 1. Champs obligatoires
    required_fields = [
        "first_name",
        "last_name",
        "birth_date",
        "birth_place",
        "phone"
    ]

    for field in required_fields:
        if field not in user or not str(user[field]).strip():
            errors.append(f"{field} is required")

    # 2. Format date (YYYY-MM-DD)
    try:
        datetime.strptime(user["birth_date"], "%Y-%m-%d")
    except:
        errors.append("Birth date must be in format YYYY-MM-DD")

    # 3. Téléphone : chiffres uniquement
    if not user["phone"].isdigit():
        errors.append("Phone must contain only digits")

    # 4. Longueur téléphone (optionnel mais recommandé)
    if len(user["phone"]) < 8:
        errors.append("Phone number is too short")

    return errors