def calculate_nadi_score(groom_nakshatra, bride_nakshatra):
    # Mapping Nakshatras to their respective Nadis
    nadi_map = {
        "Adi": ["Ashwini", "Ardra", "Punarvasu", "Uttara Phalguni", "Hasta", "Jyeshtha", "Moola", "Shatabhisha", "Purva Bhadrapada"],
        "Madhya": ["Bharani", "Mrigashira", "Pushya", "Purva Phalguni", "Chitra", "Anuradha", "Purva Ashadha", "Dhanishta", "Uttara Bhadrapada"],
        "Antya": ["Krittika", "Rohini", "Ashlesha", "Magha", "Swati", "Vishakha", "Uttara Ashadha", "Shravana", "Revati"]
    }

    # Find Nadi for each
    def get_nadi(nakshatra):
        for nadi, stars in nadi_map.items():
            if nakshatra in stars:
                return nadi
        return None

    groom_nadi = get_nadi(groom_nakshatra)
    bride_nadi = get_nadi(bride_nakshatra)

    if not groom_nadi or not bride_nadi:
        return "Invalid Nakshatra name provided."

    # Scoring Logic
    if groom_nadi == bride_nadi:
        return 0  # Nadi Dosha
    else:
        return 8  # Perfect Match


