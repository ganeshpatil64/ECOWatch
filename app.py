import streamlit as st
import requests

# 1. UI SETUP
st.set_page_config(page_title="EcoWatch", page_icon="🌍")
st.title("🌍 EcoWatch: Real-Time Environment")

# 2. USER INPUT
city = st.text_input("Enter a City Name:", placeholder="e.g. Mumbai")

# 3. THE "WAITER" (Function to fetch data)
def get_weather(city_name):
    # REPLACE 'your_api_key_here' with your actual key
    API_KEY = "d8d8462ac499f2bfc2bde48e7f9386e" 
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_KEY}&units=metric"
    
    try:
        response = requests.get(url)
        data = response.json()
        
        # Check if the city was found
        if data["cod"] != 200:
            return None, data["message"]
        return data, None
    except Exception as e:
        return None, str(e)

# 4. EXECUTION
if st.button("Check Environment"):
    # VALIDATION: Ensure input isn't empty
    if not city.strip():
        st.error("Validation Error: Please enter a city name.")
    else:
        with st.spinner('Fetching live data...'):
            data, error = get_weather(city)
            
            if error:
                st.error(f"Error: {error}")
            else:
                # 5. DYNAMIC UI DISPLAY (Requirement 2)
                st.subheader(f"Results for {data['name']}, {data['sys']['country']}")
                
                # Using Columns for a clean layout
                col1, col2 = st.columns(2)
                col1.metric("Temperature", f"{data['main']['temp']} °C")
                col2.metric("Humidity", f"{data['main']['humidity']}%")
                
                st.write(f"Condition: **{data['weather'][0]['description'].title()}**")
                st.balloons() # Just for fun!
                # --- HEALTH SCORE LOGIC (Data Modeling) ---
def calculate_eco_score(temp, humidity):
    # This is a custom formula to show "Climate Comfort"
    # It's a simple model: high heat + high humidity = lower comfort
    score = 100 - (abs(25 - temp) * 2) - (humidity / 10)
    return max(0, min(100, score)) # Keep it between 0 and 100

# Inside your 'if st.button' section:
if not error:
    temp = data['main']['temp']
    hum = data['main']['humidity']
    
    eco_score = calculate_eco_score(temp, hum)
    
    st.subheader("📊 Eco-Analysis")
    if eco_score > 70:
        st.success(f"Eco-Score: {eco_score:.1f}/100 (Optimal Conditions)")
    else:
        st.warning(f"Eco-Score: {eco_score:.1f}/100 (Sub-optimal Conditions)")