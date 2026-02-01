import swisseph as swe
import math


def get_mars_details(year, month, day, hour, lat, lon):
    # 1. Set Sidereal Mode to Lahiri (Standard for Vedic)
    swe.set_sid_mode(swe.SIDM_LAHIRI, 0.0, 0.0)

    # 2. Convert birth time to Julian Day
    jd = swe.julday(year, month, day, hour)

    # 3. Calculate Ascendant (Lagna)
    # 'W' stands for Whole Sign System (most common in Vedic)
    cusps, ascmc = swe.houses_ex(jd, lat, lon, b'W')
    ascendant_deg = ascmc[0]
    lagna_sign = int(ascendant_deg / 30) + 1

    # 4. Calculate Mars position
    # FLG_SIDEREAL + FLG_SWIEPH ensures high-precision Vedic longitude
    flags = swe.FLG_SIDEREAL | swe.FLG_SWIEPH
    mars_info, _ = swe.calc_ut(jd, swe.MARS, flags)
    mars_lon = mars_info[0]

    # 5. Determine House and Sign
    mars_sign = int(mars_lon / 30) + 1
    # House in Whole Sign = (Planet Sign - Lagna Sign + 12) % 12 + 1
    mars_house = (mars_sign - lagna_sign + 12) % 12 + 1

    sign_names = ["Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
                  "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces"]

    return {
        "mars_house": mars_house,
        "mars_sign": sign_names[mars_sign - 1],
        "lagna_sign": sign_names[lagna_sign - 1]
    }


def check_manglik_with_nullification(mars_house, mars_sign, lagna_sign, age, jupiter_aspect=False):
    """
    Checks for Manglik Dosha and common Vedic cancellation (nullification) rules.
    """
    manglik_houses = [1, 2, 4, 7, 8, 12]
    is_manglik = mars_house in manglik_houses

    if not is_manglik:
        return {"status": "Non-Manglik", "reason": "Mars is not in a Manglik house."}

    # Cancellation (Nullification) Logic
    cancellations = []

    # 1. Own Sign or Exaltation
    if mars_sign in ["Aries", "Scorpio", "Capricorn"]:
        cancellations.append(f"Mars is strong in {mars_sign} (Own/Exalted).")

    # 2. Beneficial Aspect (Jupiter)
    if jupiter_aspect:
        cancellations.append("Mars is aspected by or conjunct with Jupiter.")

    # 3. Yoga Karaka (For Cancer and Leo Ascendants)
    if lagna_sign in ["Cancer", "Leo"]:
        cancellations.append(f"Mars is a Yoga Karaka for {lagna_sign} Lagna.")

    # 4. Age Factor
    if age >= 28:
        cancellations.append("Native is over 28 years old (Dosha effects reduce).")

    # 5. Specific House/Sign Combinations
    house_sign_combos = {4: "Scorpio", 7: "Capricorn", 8: "Sagittarius", 12: "Taurus"}
    if house_sign_combos.get(mars_house) == mars_sign:
        cancellations.append(f"Mars in house {mars_house} in {mars_sign} nullifies Dosha.")

    if cancellations:
        return {
            "status": "Manglik (Nullified)",
            "severity": "Low/None",
            "reasons": cancellations
        }

    return {
        "status": "Manglik",
        "severity": "High" if mars_house in [7, 8] else "Partial",
        "reasons": ["No major nullification rules met."]
    }
