varna_map = {
    'Ashwini': 4, 'Bharani': 4, 'Krittika': 3, 'Rohini': 2, 'Mrigashira': 1,
    'Ardra': 1, 'Punarvasu': 2, 'Pushya': 3, 'Ashlesha': 4, 'Magha': 4,
    'Purva Phalguni': 3, 'Uttara Phalguni': 2, 'Hasta': 1, 'Chitra': 1,
    'Swati': 2, 'Vishakha': 3, 'Anuradha': 4, 'Jyeshtha': 4, 'Mula': 3,
    'Purva Ashadha': 2, 'Uttara Ashadha': 1, 'Shravana': 1, 'Dhanishta': 2,
    'Shatabhisha': 3, 'Purva Bhadrapada': 4, 'Uttara Bhadrapada': 4, 'Revati': 3
}

def get_varna_score(bride_nakshatra, groom_nakshatra):
    """
    Calculates Varna Koota score (0 or 1).
    Rules: Groom Varna >= Bride Varna for 1 point.
    """
    # Get numerical value (higher is better)
    b_varna = varna_map.get(bride_nakshatra, 0)
    g_varna = varna_map.get(groom_nakshatra, 0)

    # 1.5.4 - Groom's Varna should be equal to or higher than that of the bride.
    if g_varna >= b_varna:
        return 1
    else:
        return 0

