def calculate_gana_score(bride_nakshatra, groom_nakshatra):
    # 1. Define Gana groups
    deva = ["Ashwini", "Mrigashirsha", "Punarvasu", "Pushya", "Hasta", "Swati", "Anuradha", "Shravana", "Revati"]
    manushya = ["Bharani", "Rohini", "Ardra", "Purva Phalguni", "Uttara Phalguni", "Purva Ashadha", "Uttara Ashadha",
                "Purva Bhadrapada", "Uttara Bhadrapada"]
    rakshasa = ["Krittika", "Aslesha", "Magha", "Chitra", "Visakha", "Jyeshta", "Moola", "Dhanishta", "Satabhisha"]

    # Function to get Gana from Nakshatra
    def get_gana(nakshatra):
        if nakshatra in deva: return "Deva"
        if nakshatra in manushya: return "Manushya"
        if nakshatra in rakshasa: return "Rakshasa"
        return None

    bg = get_gana(bride_nakshatra)
    gg = get_gana(groom_nakshatra)

    if not bg or not gg:
        return "Invalid Nakshatra Name"

    # 2. Apply Gana Koota Rules (Source 1.1.8)
    score = 0
    if bg == gg:
        score = 6  # Same Gana
    elif (bg == "Deva" and gg == "Manushya") or (bg == "Manushya" and gg == "Deva"):
        score = 6  # Deva-Manushya
    elif (bg == "Deva" and gg == "Rakshasa") or (bg == "Rakshasa" and gg == "Deva"):
        score = 1  # Deva-Rakshasa is 1 or 0, commonly 1 (low)
    elif (bg == "Manushya" and gg == "Rakshasa") or (bg == "Rakshasa" and gg == "Manushya"):
        # Specific exception: If Bride is Rakshasa and Groom is Manushya, it's 0,
        # but sometimes interpreted differently. Standard: 0.
        score = 0

        # Correction based on exact Astroyogi data (1.1.8):
    # Deva-Manuj = 5/6, Rakshas-Deva/Manuj = 0/1.
    # Let's use the most standard 1.1.8 rules:

    if bg == gg:
        score = 6
    elif {bg, gg} == {"Deva", "Manushya"}:
        score = 5  # Adjusted per 1.1.8
    elif {bg, gg} == {"Deva", "Rakshasa"}:
        score = 1  # Very low, often 0, but 1 is in 1.1.8
    elif {bg, gg} == {"Manushya", "Rakshasa"}:
        score = 0  # Gana Dosha

    return {
        "Bride Gana": bg,
        "Groom Gana": gg,
        "Gana Score": score,
        "Message": "Excellent" if score == 6 else "Moderate" if score == 5 else "Bad (Gana Dosha)"
    }

