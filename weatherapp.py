import streamlit as st
import requests

st.title("Weather")
st.markdown("Get the current weather information for any city.")

area = st.text_input("Area:")

if area:
    api_key = "8f33d1e40dabafd54cf56b6a58846baa"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={area}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            temperature = data["main"]["temp"]
            weather_description = data["weather"][0]["description"]
            humidity = data["main"]["humidity"]
            wind_speed = data["wind"]["speed"]
            city_name = data["name"]
            country = data["sys"]["country"]

            st.subheader(f"Weather in {city_name}, {country}")
            
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Temperature", f"{temperature}°C")
                st.metric("Humidity", f"{humidity}%")
            with col2:
                st.metric("Description", weather_description.capitalize())
                st.metric("Wind Speed", f"{wind_speed} m/s")

        elif response.status_code == 404:
            st.error("City not found. Please enter a valid city name.")
        
        else:
            st.error(f"Error fetching data: {data.get('message', 'Unknown error')}")

    except requests.exceptions.RequestException as e:
        st.error(f"A network error occurred: {e}")