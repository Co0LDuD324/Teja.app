import streamlit as st
import requests
from gtts import gtts
from io import BytesIO


st.set_page_config(
    page title="AI Weather Bot",
    page_icon="🌦️"
)

st.title("🌦️ AI Weather Bot")
st.write("Enter any city and get live weather + AI advice")


def get_city(city):

    url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
    data = request.get(url).json()

    if "results" in data: 
        return data["results"][0]

        return None



    def get_weather(lat,lon):

        url = (
            f"https://api.open-meteo.com/v1/forecast?"
            f"latitude={lat}&longitude={lon}"
            "&current=temperature_2m,wind_speed+10m"
            "&daily=precipitation_probability_max"
        )

        return requests .get(url).json()


    
    def advice(temp, rain):

        if temp > 30:
            return "It is hot today, Drink water and stay cool."

        elif temp < 10:
            return "It is cold today. wear warm clothes."

        elif rain > 50:
            return "rain is likely. carry an umbrella."

        else:
            return "The weather looks good. Enjoy your day!"



    def speak(text):

        audio = BytesIO()

        tts = gTTS (text)

        tts.write_to_fp(audio)

        return audio




    city = st.text_input(
        "Enter city:",
        "New York"
    
    )


    if st.button("Check Weather"):

        place = get_city(city)


        if place: 

            lat =place["latitude"]
            lon = place["longitude")]

            weather = get_weather(
                lat,
                lon
            )


            temp_c = weather["current"]["temperature_2m"]

            temp_f = round (
                temp _c * 9/5 + 32, 
                1
            )

            wind = weather["current"]["wind_speed_10m"]

            rain = weather["daily"]["precipitation_probablility_max"][0]


            msg = advice(
                temp_c,
                rain
            )


            st.success(
                f"""
            🎈{city}

            🌡️Temperature:
            {temp_c}°C | {temp_f}°F

            💨 Wind:
            {wind} km/h

            ☂️ Rain:
            {rain}%

            🤖 AI Advice:
            {msg}
            """
                    )

                    
                    Speech = f"""
                    the temperature in {city} is
                    {temp_f} degrees Fahrenheit.

                    rain probability is {rain} percent.

                    {msg}
                    """


                    audio = speak(speech)

                    
                    st.audio(
                        audio,
                        format="audio/mp3"
                    )


                
                else:
                    st.error("city not found")