from geocode.geocode import Geocode
from vedicastro.VedicAstro import VedicHoroscopeData


def get_longitude(city,state,country):
    gc = Geocode()
    gc.load()

    # Your location input (example)
    city_state_country = f"{city} {state}, {country}"

    # Decode the location
    locations = gc.decode(city_state_country)

    if locations:
        # Get the first result
        location = locations[0]

        longitude = location.get("longitude")


        return longitude


def get_latitude(city,state,country):
    gc = Geocode()
    gc.load()

    # Your location input (example)
    city_state_country = f"{city} {state}, {country}"

    # Decode the location
    locations = gc.decode(city_state_country)

    if locations:
        # Get the first result
        location = locations[0]
        latitude = location.get("latitude")

        return latitude

def get_zodia_sign(birth_year,birth_month,birth_day,birth_lat,birth_lon,birth_hour,birth_minutes,birth_second):


    # Step 2: Initialize chart generator
    vh = VedicHoroscopeData(year= birth_year,month=birth_month,day=birth_day,latitude=birth_lat,longitude=birth_lon,hour=birth_hour,minute=birth_minutes,second=birth_second,utc=5.5)
    chart = vh.generate_chart()

    # Step 3: Extract Rashi (Moon Sign)
    planets_df = vh.get_planets_data_from_chart(chart)


    # Filter for Moon data
    moon_tuple = next((item for item in planets_df if item[0] == 'Moon'), None)

    if moon_tuple:
        # Usually index 1 or index 3 holds the Sign name depending on the version
        # Print the whole tuple once to be sure: print(moon_tuple)
        rashi = moon_tuple[1]
        return rashi
