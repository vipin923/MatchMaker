

from fastapi import FastAPI
from pydantic import BaseModel
from Zodia_Sign import *
from check_manglik_dosh import *
from nakshatra_finder import get_nakshatra_person
from calculate_varna import get_varna_score
from calculate_vasya import calculate_vasya_score
from calculate_bhakoot import *
from calculate_yoni import *
from calculate_Gana import calculate_gana_score
from calculate_Grah_Maitri import calculate_graha_maitri
from calculate_nadi import calculate_nadi_score
from calculate_tara import calculate_tara_score


class Zodiac(BaseModel):
    b_year: int
    b_month :int
    b_day:int
    b_city:str
    b_state:str
    b_country:str
    b_hour:int
    b_min :int
    b_sec:int
    age : int

class Matching(BaseModel):
    bride_nakshatra: str
    groom_nakshatra:str
    bride_rashi:str
    groom_rashi:str


app = FastAPI()

@app.post("/zodiac-sign")
def get_zodiac(data:Zodiac):
    longitude = get_longitude(data.b_city,data.b_state,data.b_country)
    latitude = get_latitude(data.b_city,data.b_state,data.b_country)
    zodiac_sign = get_zodia_sign(data.b_year,data.b_month,data.b_day,latitude,longitude,data.b_hour,data.b_min,data.b_sec)
    return zodiac_sign

@app.post("/check-manglik")
def check_manglic_dosh(data:Zodiac):
    longitude = get_longitude(data.b_city, data.b_state, data.b_country)
    latitude = get_latitude(data.b_city, data.b_state, data.b_country)
    detail = get_mars_details(data.b_year,data.b_month,data.b_day,data.b_hour,data.b_min,data.b_sec,latitude,longitude)
    return  check_manglik_with_nullification(detail['mars_house'],detail['mars_sign'],detail['lagna_sign'],data.age)

@app.post("/nakshatra")
def check_nakshatra(data:Zodiac):
    longitude = get_longitude(data.b_city, data.b_state, data.b_country)
    latitude = get_latitude(data.b_city, data.b_state, data.b_country)
    return get_nakshatra_person(data.b_year,data.b_month,data.b_day,data.b_hour,data.b_min,data.b_sec,latitude,longitude)

@app.post("/marriage-compare")
def check_guna_marriage(data:Matching):
    varna = get_varna_score(data.bride_nakshatra,data.groom_nakshatra)
    vasya = calculate_vasya_score(data.bride_rashi,data.groom_rashi)
    tara = calculate_tara_score(data.bride_rashi,data.groom_rashi)
    yoni = get_yoni_score(data.groom_nakshatra,data.bride_nakshatra)
    garha_maitri  = calculate_graha_maitri(data.bride_rashi,data.groom_rashi)
    nadi_dosha = calculate_nadi_score(data.groom_nakshatra,data.bride_nakshatra)
    gana = calculate_gana_score(data.bride_nakshatra,data.groom_nakshatra)
    bhakoot = calculate_bhakoot(data.bride_rashi,data.groom_rashi)
    bhakoot_cancellation = calculate_bhakoot_with_cancellation(data.groom_rashi,data.bride_rashi)
    return vasya,varna,tara,yoni,garha_maitri,nadi_dosha,gana,bhakoot,bhakoot_cancellation














