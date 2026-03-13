import streamlit as st
import requests

# --- 1. PAGE CONFIG ---
st.set_page_config(page_title="EcoWatch Pro", page_icon="🌍")

# --- 2. SESSION MEMORY (Prevents the app from forgetting) ---
if 'history' not in st.session_state:
    st.session_state.history = []

# --- 3. THE BRAIN (Data Fetching) ---
def get_weather_data(city_name):
    # Your API Key from the screenshot
    API_KEY = "ed90e9b7d7d343a28dbb2c9bf045285b" 
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url, timeout=5)
        data = response.json()
        if response.status_code == 200:
            return data, None
        else:
            return None, data.get("message", "City not found")
    except Exception as e:
        return None, "Connection Error"

# --- 4. SIDEBAR HISTORY ---
st.sidebar.title("🕒 Recent Searches")
for h in st.session_state.history[::-1]:
    st.sidebar.info(h)

# --- 5. MAIN UI ---
st.title("🌍 EcoWatch Tracker")
city = st.text_input("Enter a City Name:", placeholder="e.g. Mumbai")

if st.button("Check Environment"):
    clean_city = city.strip()
    
    # IMPORTANT: We define these as None first so the 'NameError' disappears!
    data = None
    error = None

    if not clean_city:
        st.error("⚠️ Validation Error: Please enter a city name.")
    else:
        with st.spinner("Fetching live data..."):
            data, error = get_weather_data(clean_city)
            
            # Now 'error' is guaranteed to exist
            if error:
                st.error(f"❌ API Error: {error.title()}")
            elif data:
                # SUCCESS: Extract data
                temp = data['main']['temp']
                hum = data['main']['humidity']
                name = data['name']
                
                # Update History
                st.session_state.history.append(f"{name}: {temp}°C")
                
                # Show results in clean metrics
                col1, col2 = st.columns(2)
                col1.metric("Temperature", f"{temp} °C")
                col2.metric("Humidity", f"{hum}%")
                st.balloons()