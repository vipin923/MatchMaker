
from datetime import datetime
from jyotishganit import calculate_birth_chart


def get_nakshatra_person(birth_year,birth_month,birth_day,birth_hrs,birth_min,birth_sec,lat,long):
    chart = calculate_birth_chart(
        birth_date=datetime(year=birth_year,month= birth_month,day=birth_day,hour=birth_hrs,minute=birth_min,second=birth_sec,),
    latitude = lat, longitude = long, timezone_offset = 5.5
    )
    return chart.panchanga.nakshatra


