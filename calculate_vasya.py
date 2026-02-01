




def calculate_vasya_score(bride_rashi, groom_rashi):
    """
    Calculates Vasya Koota score (0-2) based on Moon Signs.
    """
    # Define Vasya Groups (1-12)
    # 1: Aries, 2: Taurus, 3: Gemini, 4: Cancer, 5: Leo, 6: Virgo,
    # 7: Libra, 8: Scorpio, 9: Sagittarius, 10: Capricorn, 11: Aquarius, 12: Pisces

    vasya_groups = {
        'Aries': 'Chatushpada', 'Taurus': 'Chatushpada',
        'Gemini': 'Manav', 'Cancer': 'Jalchar',
        'Leo': 'Vanchar', 'Virgo': 'Manav',
        'Libra': 'Manav', 'Scorpio': 'Keet',
        'Sagittarius': 'Chatushpada', 'Capricorn': 'Jalchar',
        'Aquarius': 'Manav', 'Pisces': 'Jalchar'
    }

    b_vasya = vasya_groups.get(bride_rashi)
    g_vasya = vasya_groups.get(groom_rashi)

    # Scoring Matrix based on Drik Panchang/Astroyogi
    score_matrix = {
        ('Chatushpada', 'Chatushpada'): 2, ('Chatushpada', 'Nara'): 1,
        ('Chatushpada', 'Jalchar'): 1, ('Chatushpada', 'Vanacara'): 1.5,
        ('Chatushpada', 'Keet'): 1,

        ('Nara', 'Chatushpada'): 1, ('Nara', 'Nara'): 2,
        ('Nara', 'Jalchar'): 1.5, ('Nara', 'Vanacara'): 0,
        ('Nara', 'Keet'): 1,

        ('Jalchar', 'Chatushpada'): 1, ('Jalchar', 'Nara'): 1.5,
        ('Jalchar', 'Jalchar'): 2, ('Jalchar', 'Vanacara'): 1,
        ('Jalchar', 'Keet'): 1,

        ('Vanacara', 'Chatushpada'): 0, ('Vanacara', 'Nara'): 0,
        ('Vanacara', 'Jalchar'): 0, ('Vanacara', 'Vanacara'): 2,
        ('Vanacara', 'Keet'): 0,

        ('Keet', 'Chatushpada'): 1, ('Keet', 'Nara'): 1,
        ('Keet', 'Jalchar'): 1, ('Keet', 'Vanacara'): 0,
        ('Keet', 'Keet'): 2
    }

    score = score_matrix.get((b_vasya, g_vasya), 0)
    return score

