import streamlit as st
import requests

# State capitals dictionary
STATE_CAPITALS = {
    "Andhra Pradesh": "Amaravati",
    "Arunachal Pradesh": "Itanagar",
    "Assam": "Dispur",
    "Bihar": "Patna",
    "Chhattisgarh": "Raipur",
    "Goa": "Panaji",
    "Gujarat": "Gandhinagar",
    "Haryana": "Chandigarh",
    "Himachal Pradesh": "Shimla",
    "Jharkhand": "Ranchi",
    "Karnataka": "Bengaluru",
    "Kerala": "Thiruvananthapuram",
    "Madhya Pradesh": "Bhopal",
    "Maharashtra": "Mumbai",
    "Manipur": "Imphal",
    "Meghalaya": "Shillong",
    "Mizoram": "Aizawl",
    "Nagaland": "Kohima",
    "Odisha": "Bhubaneswar",
    "Punjab": "Chandigarh",
    "Rajasthan": "Jaipur",
    "Sikkim": "Gangtok",
    "Tamil Nadu": "Chennai",
    "Telangana": "Hyderabad",
    "Tripura": "Agartala",
    "Uttar Pradesh": "Lucknow",
    "Uttarakhand": "Dehradun",
    "West Bengal": "Kolkata"
}

# Page config
st.set_page_config(page_title="India Weather", page_icon="🌤️")

# Title
st.title("🌤️ India State Weather")
st.write("Select a state to get the current temperature of its capital city")

# State selection
selected_state = st.selectbox("Choose a State", sorted(STATE_CAPITALS.keys()))

# Get Weather button
if st.button("Get Weather", type="primary"):
    capital = STATE_CAPITALS[selected_state]
    
    with st.spinner(f"Fetching weather data for {capital}..."):
        try:
            # Using Open-Meteo API (free, no API key needed)
            # First, get coordinates using geocoding
            geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={capital},India&count=1&language=en&format=json"
            geo_response = requests.get(geo_url)
            geo_data = geo_response.json()
            
            if "results" in geo_data and len(geo_data["results"]) > 0:
                lat = geo_data["results"][0]["latitude"]
                lon = geo_data["results"][0]["longitude"]
                
                # Get weather data
                weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,weather_code&timezone=Asia/Kolkata"
                weather_response = requests.get(weather_url)
                weather_data = weather_response.json()
                
                # Display results
                st.success(f"Weather for {capital}, {selected_state}")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    temp = weather_data["current"]["temperature_2m"]
                    st.metric("Temperature", f"{temp}°C")
                
                with col2:
                    humidity = weather_data["current"]["relative_humidity_2m"]
                    st.metric("Humidity", f"{humidity}%")
                
                st.info(f"📍 Coordinates: {lat}, {lon}")
                
            else:
                st.error(f"Could not find location data for {capital}")
                
        except Exception as e:
            st.error(f"Error fetching weather data: {str(e)}")
            st.info("Please try again later.")