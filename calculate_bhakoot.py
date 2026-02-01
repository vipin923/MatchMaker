def calculate_bhakoot(bride_rashi, groom_rashi):
    # Mapping Rashi names to positions (1-12)
    rashi_map = {
        "Aries": 1, "Taurus": 2, " Gemini": 3, "Cancer": 4,
        "Leo": 5, "Virgo": 6, "Libra": 7, "Scorpio": 8,
        "Sagittarius": 9, "Capricorn": 10, "Aquarius": 11, "Pisces": 12
    }

    # Standardize inputs
    b = rashi_map.get(bride_rashi.capitalize())
    g = rashi_map.get(groom_rashi.capitalize())

    if not b or not g:
        return "Invalid Rashi Name"

    # Calculate relative position (from groom to bride)
    # Using modulo to keep it within 1-12 range
    position = (b - g) % 12
    if position == 0: position = 12  # Same Rashi

    # Bhakoot Table Mapping
    # Auspicious: 1/1, 1/7, 3/11, 4/10
    # Inauspicious: 2/12, 5/9, 6/8
    if position in [1, 7, 3, 11, 4, 10]:
        score = 7
        result = "Auspicious (No Dosha)"
    else:
        score = 0
        result = "Bhakoot Dosha"

    return {
        "Position": f"{position}/12",
        "Score": score,
        "Result": result
    }


def calculate_bhakoot_with_cancellation(groom_sign, bride_sign):
    rashis = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
              "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]

    # Rashi Lords Mapping
    rashi_lords = {
        "Aries": "Mars", "Scorpio": "Mars",
        "Taurus": "Venus", "Libra": "Venus",
        "Gemini": "Mercury", "Virgo": "Mercury",
        "Cancer": "Moon", "Leo": "Sun",
        "Sagittarius": "Jupiter", "Pisces": "Jupiter",
        "Capricorn": "Saturn", "Aquarius": "Saturn"
    }

    # Planetary Friendship (Mutual)
    # Based on standard Vedic Friendship tables
    friends = {
        "Sun": ["Moon", "Mars", "Jupiter"],
        "Moon": ["Sun", "Mercury"],
        "Mars": ["Sun", "Moon", "Jupiter"],
        "Mercury": ["Sun", "Venus"],
        "Jupiter": ["Sun", "Moon", "Mars"],
        "Venus": ["Mercury", "Saturn"],
        "Saturn": ["Mercury", "Venus"]
    }

    g_idx, b_idx = rashis.index(groom_sign), rashis.index(bride_sign)
    dist_g_to_b = (b_idx - g_idx) % 12 + 1
    dist_b_to_g = (g_idx - b_idx) % 12 + 1
    rel = sorted([dist_g_to_b, dist_b_to_g])

    # Initial score based on distance
    if rel in [[1, 1], [7, 7], [3, 11], [4, 10]]:
        return 7, "No Dosha"

    # Check for Cancellation (Parihar)
    lord_g = rashi_lords[groom_sign]
    lord_b = rashi_lords[bride_sign]

    # Rule 1: Same Rashi Lord
    if lord_g == lord_b:
        return 7, f"Dosha Cancelled (Same Lord: {lord_g})"

    # Rule 2: Mutual Friendship
    if lord_b in friends.get(lord_g, []) or lord_g in friends.get(lord_b, []):
        return 7, f"Dosha Cancelled (Friendly Lords: {lord_g} & {lord_b})"

    return 0, "Bhakoot Dosha Exists"

