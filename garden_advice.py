# Prompt the user for the current season and plant type
season = input("Enter the season (summer, winter, spring, autumn): ").strip().lower()
plant_type = input("Enter the plant type (flower, vegetable, herb): ").strip().lower()

# Store gardening advice in dictionaries for easy lookup and expansion
season_advice = {
    "summer": "Water your plants regularly and provide some shade.",
    "winter": "Protect your plants from frost with covers.",
    "spring": "Prepare the soil with compost and start planting seedlings.",
    "autumn": "Clear fallen leaves and apply mulch to retain moisture.",
}

plant_advice = {
    "flower": "Use fertiliser to encourage blooms.",
    "vegetable": "Keep an eye out for pests!",
    "herb": "Trim regularly to promote bushy growth.",
}

# Build the gardening advice using dictionary lookups with fallback defaults
advice = ""
advice += season_advice.get(season, "No advice for this season.") + "\n"
advice += plant_advice.get(plant_type, "No advice for this type of plant.")

# Print the generated advice
print("\n" + advice)

# TODO: Examples of possible features to add:
# - Add detailed comments explaining each block of code.
# - Refactor the code into functions for better readability and modularity.
# - Recommend plants based on the entered season.