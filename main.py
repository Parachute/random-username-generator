import random

adjectives = ["Silent", "Swift", "Shadow", "Neon", "Cosmic", "Crimson"]
nouns = ["Falcon", "Pixel", "Voyager", "Nova", "Cipher", "Drift"]

username = random.choice(adjectives) + random.choice(nouns) + str(random.randint(1, 999))

print("🎲 Generated username:", username)
