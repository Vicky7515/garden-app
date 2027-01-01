"""
Garden Advice Application

Provides tailored gardening tips and seasonal plant recommendations
based on user input for the current season and plant type.
"""

# Dictionary mapping seasons to general seasonal gardening advice
SEASON_ADVICE = {
    "summer": "Water your plants regularly and provide some shade.",
    "winter": "Protect your plants from frost with covers.",
    "spring": "Prepare the soil with compost and start planting seedlings.",
    "autumn": "Clear fallen leaves and apply mulch to retain moisture.",
}

# Dictionary mapping plant types to specific care instructions
PLANT_ADVICE = {
    "flower": "Use fertiliser to encourage blooms.",
    "vegetable": "Keep an eye out for pests!",
    "herb": "Trim regularly to promote bushy growth.",
}

# Dictionary mapping each season to recommended plants to grow
SEASONAL_RECOMMENDATIONS = {
    "summer": ["Sunflowers", "Tomatoes", "Basil"],
    "winter": ["Pansies", "Kale", "Rosemary"],
    "spring": ["Marigolds", "Lettuce", "Mint"],
    "autumn": ["Chrysanthemums", "Spinach", "Thyme"],
}


def get_season_advice(season: str) -> str:
    """Return gardening advice for the given season."""
    return SEASON_ADVICE.get(season, "No advice for this season.")


def get_plant_advice(plant_type: str) -> str:
    """Return care advice for the given plant type."""
    return PLANT_ADVICE.get(plant_type, "No advice for this type of plant.")


def recommend_plants(season: str) -> str:
    """Return a formatted recommendation of plants suited to the given season."""
    plants = SEASONAL_RECOMMENDATIONS.get(season)
    if plants:
        return f"Recommended plants for {season}: {', '.join(plants)}."
    return "No plant recommendations available for this season."


def main() -> None:
    """Collect user input and display personalised gardening advice."""
    # Prompt user for season and plant type, normalising input to lowercase
    season = input(
        "Enter the season (summer, winter, spring, autumn): "
    ).strip().lower()
    plant_type = input(
        "Enter the plant type (flower, vegetable, herb): "
    ).strip().lower()

    # Gather seasonal advice, plant care advice, and seasonal recommendations
    advice_lines = [
        get_season_advice(season),
        get_plant_advice(plant_type),
        recommend_plants(season),
    ]

    # Display the combined gardening advice to the user
    print("\n--- Gardening Advice ---")
    for line in advice_lines:
        print(line)


if __name__ == "__main__":
    main()