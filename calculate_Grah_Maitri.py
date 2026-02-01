def calculate_graha_maitri(bride_rashi, groom_rashi):
    # 1. Map Rashi to Ruling Planet
    rashi_lords = {
        "Aries": "Mars", "Scorpio": "Mars",
        "Taurus": "Venus", "Libra": "Venus",
        "Gemini": "Mercury", "Virgo": "Mercury",
        "Cancer": "Moon",
        "Leo": "Sun",
        "Sagittarius": "Jupiter", "Pisces": "Jupiter",
        "Capricorn": "Saturn", "Aquarius": "Saturn"
    }

    # 2. Define Planetary Friendships (who is friendly to whom)
    # Friendships: Sun(Moon,Mars,Jup), Moon(Sun,Merc), Mars(Sun,Moon,Jup),
    # Merc(Sun,Ven), Jup(Sun,Moon,Mars), Ven(Merc,Sat), Sat(Merc,Ven)
    friends = {
        "Sun": ["Moon", "Mars", "Jupiter"],
        "Moon": ["Sun", "Mercury"],
        "Mars": ["Sun", "Moon", "Jupiter"],
        "Mercury": ["Sun", "Venus"],
        "Jupiter": ["Sun", "Moon", "Mars"],
        "Venus": ["Mercury", "Saturn"],
        "Saturn": ["Mercury", "Venus"]
    }

    # 3. Define Enemies
    enemies = {
        "Sun": ["Venus", "Saturn"],
        "Moon": [], # No natural enemies
        "Mars": ["Mercury"],
        "Mercury": ["Moon"],
        "Jupiter": ["Venus", "Mercury"],
        "Venus": ["Sun", "Moon"],
        "Saturn": ["Sun", "Moon", "Mars"]
    }

    lord_b = rashi_lords.get(bride_rashi)
    lord_g = rashi_lords.get(groom_rashi)

    if not lord_b or not lord_g:
        return "Invalid Rashi"

    # 4. Scoring Logic
    if lord_b == lord_g:
        score = 5
    elif lord_g in friends.get(lord_b, []) and lord_b in friends.get(lord_g, []):
        score = 5
    elif (lord_g in friends.get(lord_b, []) or lord_b in friends.get(lord_g, [])) and \
         (lord_g not in enemies.get(lord_b, []) and lord_b not in enemies.get(lord_g, [])):
        score = 4
    elif lord_g not in enemies.get(lord_b, []) and lord_b not in enemies.get(lord_g, []):
        score = 3
    elif (lord_g in enemies.get(lord_b, []) and lord_b in friends.get(lord_g, [])) or \
         (lord_b in enemies.get(lord_g, []) and lord_g in friends.get(lord_b, [])):
        score = 1
    elif lord_g in enemies.get(lord_b, []) or lord_b in enemies.get(lord_g, []):
        # Additional check for 0.5 points if one is neutral and one is enemy
        score = 0.5 if (lord_g in enemies.get(lord_b, []) and lord_b in friends.get(lord_g, [])) else 0
        # Refined rule based on search: if one enemy, one friend = 1, if enemy-neutral = 0.5
        # Simplified for logic:
        if (lord_g in enemies.get(lord_b, []) and lord_b in friends.get(lord_g, [])) or \
           (lord_b in enemies.get(lord_g, []) and lord_g in friends.get(lord_b, [])):
            score = 1
        else:
            score = 0 # Both enemies or one enemy-one neutral
    else:
        score = 0

    return score

