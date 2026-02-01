yoni_matrix = {
    "Horse":    {"Horse": 4, "Snake": 3, "Deer": 3, "Monkey": 3, "Buffalo": 0},
    "Elephant": {"Elephant": 4, "Goat": 3, "Snake": 3, "Buffalo": 3, "Monkey": 3, "Lion": 0},
    "Goat":     {"Goat": 4, "Elephant": 3, "Cow": 3, "Mongoose": 3, "Monkey": 0},
    "Snake":    {"Snake": 4, "Horse": 3, "Elephant": 3, "Mongoose": 0},
    "Dog":      {"Dog": 4, "Deer": 0},
    "Cat":      {"Cat": 4, "Deer": 3, "Monkey": 3, "Rat": 0},
    "Rat":      {"Rat": 4, "Cat": 0},
    "Cow":      {"Cow": 4, "Goat": 3, "Buffalo": 3, "Deer": 3, "Tiger": 0},
    "Buffalo":  {"Buffalo": 4, "Elephant": 3, "Cow": 3, "Horse": 0},
    "Tiger":    {"Tiger": 4, "Cow": 0},
    "Deer":     {"Deer": 4, "Horse": 3, "Cat": 3, "Cow": 3, "Dog": 0},
    "Monkey":   {"Monkey": 4, "Horse": 3, "Elephant": 3, "Cat": 3, "Mongoose": 3, "Goat": 0},
    "Mongoose": {"Mongoose": 4, "Goat": 3, "Monkey": 3, "Snake": 0},
    "Lion":     {"Lion": 4, "Elephant": 0}
}
nakshatra_to_animal = {
    "Ashwini": "Horse", "Shatabhisha": "Horse",
    "Bharani": "Elephant", "Revati": "Elephant",
    "Krittika": "Goat", "Pushya": "Goat",
    "Rohini": "Snake", "Mrigashira": "Snake",
    "Ardra": "Dog", "Mula": "Dog",
    "Punarvasu": "Cat", "Ashlesha": "Cat",
    "Magha": "Rat", "Purva Phalguni": "Rat",
    "Uttara Phalguni": "Cow", "Uttara Bhadrapada": "Cow",
    "Hasta": "Buffalo", "Swati": "Buffalo",
    "Chitra": "Tiger", "Vishakha": "Tiger",
    "Anuradha": "Deer", "Jyeshtha": "Deer",
    "Purvashada": "Monkey", "Shravana": "Monkey",
    "Uttara Ashadha": "Mongoose",
    "Dhanishta": "Lion", "Purva Bhadrapada": "Lion"
}
def get_yoni_score(groom_nak, bride_nak):
    # Try direct lookup, then reverse lookup, default to 2
    g_nak = groom_nak.title().strip()
    b_nak = bride_nak.title().strip()

    # 1. Get Animals
    g_animal = nakshatra_to_animal.get(g_nak)
    b_animal = nakshatra_to_animal.get(b_nak)
    score = yoni_matrix.get(g_animal, {}).get(b_animal)
    if score is None:
        score = yoni_matrix.get(b_animal, {}).get(g_animal, 2)
    return score

def calculate_marriage_yoni(groom_nak, bride_nak):
    # Standardize input to match dictionary keys
    g_nak = groom_nak.title().strip()
    b_nak = bride_nak.title().strip()

    # 1. Get Animals
    g_animal = nakshatra_to_animal.get(g_nak)
    b_animal = nakshatra_to_animal.get(b_nak)

    if not g_animal or not b_animal:
        return "Error: Invalid Nakshatra Name"

    # 2. Get Score from our previous matrix logic
    score = get_yoni_score(g_animal, b_animal)

    return {
        "Groom": f"{g_nak} ({g_animal})",
        "Bride": f"{b_nak} ({b_animal})",
        "Score": f"{score}/4",
        "Result": "Match" if score >= 2 else "Yoni Dosha (Incompatible)"
    }

