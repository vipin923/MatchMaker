def calculate_tara_score(bride_nak, groom_nak):
    """
    Calculates Tara Koota score (0, 1.5, or 3)
    """
    # 27 Nakshatras List
    nakshatras = [
        "Ashwini", "Bharani", "Krittika", "Rohini", "Mrigashira", "Ardra",
        "Punarvasu", "Pushya", "Ashlesha", "Magha", "Purva Phalguni",
        "Uttara Phalguni", "Hasta", "Chitra", "Swati", "Vishakha",
        "Anuradha", "Jyeshtha", "Mula", "Purva Ashadha", "Uttara Ashadha",
        "Shravana", "Dhanishta", "Shatabhisha", "Purva Bhadrapada",
        "Uttara Bhadrapada", "Revati"
    ]

    try:
        # Get 1-indexed position
        b_idx = nakshatras.index(bride_nak) + 1
        g_idx = nakshatras.index(groom_nak) + 1
    except ValueError:
        return "Invalid Nakshatra Name"

    # 1. Count from Bride to Groom
    count_b_to_g = (g_idx - b_idx + 1)
    if count_b_to_g <= 0: count_b_to_g += 27

    # 2. Count from Groom to Bride
    count_g_to_b = (b_idx - g_idx + 1)
    if count_g_to_b <= 0: count_g_to_b += 27

    # 3. Divide by 9 and find remainder (0 means 9 in this context,
    # but 0,2,4,6,8 covers all even cases)
    rem1 = count_b_to_g % 9
    rem2 = count_g_to_b % 9

    # 4. Scoring Logic
    # Even remainders (0, 2, 4, 6, 8) are considered auspicious
    if rem1 % 2 == 0 and rem2 % 2 == 0:
        return 3.0
    elif rem1 % 2 == 0 or rem2 % 2 == 0:
        return 1.5
    else:
        return 0.0




