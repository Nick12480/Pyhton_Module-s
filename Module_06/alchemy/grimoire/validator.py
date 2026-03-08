def validate_ingredients(ingredients: str) -> str:
    valid_elements = {"fire", "water", "earth", "air"}
    status = "VALID" if any(
        element in ingredients.lower() for element in valid_elements
        ) else "INVALID"
    return f"{ingredients} - {status}"
