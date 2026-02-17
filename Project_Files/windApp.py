import numpy as np
import pickle
import requests
import pandas as pd
from flask import Flask, render_template, request

app = Flask(__name__)

# Load the trained model
try:
    model = pickle.load(open('power_prediction.sav', 'rb'))
except FileNotFoundError:
    print("Model file not found. Please ensure 'power_prediction.sav' exists.")
    model = None

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        try:
            # Check if using Manual Input or API
            input_type = request.form.get('input_type')
            
            if input_type == 'manual':
                wind_speed = float(request.form['wind_speed'])
                wind_direction = float(request.form['wind_direction'])
                temperature = float(request.form['temperature'])
                theoretical_power = float(request.form['theoretical_power'])
                
                input_data = pd.DataFrame([[wind_speed, wind_direction, theoretical_power, temperature]], 
                                        columns=['Wind Speed (m/s)', 'Wind Direction (°)', 'Theoretical_Power_Curve (KWh)', 'Ambient Temperature (°C)'])
                prediction = model.predict(input_data)
                output = round(prediction[0], 2)
                
                return render_template('result.html', prediction_text=f'Predicted Energy Output: {output} kW')
            
            elif input_type == 'api':
                city = request.form['city']
                api_key = request.form['api_key'] # User must provide their own key or we use a demo one if available
                
                # Mock API for testing
                if api_key.lower() == 'test':
                    # Return dummy data for testing purposes
                    wind_speed = 12.5
                    wind_direction = 180
                    temperature = 20.0
                    
                    # Estimate theoretical power
                    def estimate_theoretical_power(ws):
                        if ws < 3 or ws > 25: return 0
                        p = 3600 * ((ws - 3) / (12 - 3))**3
                        return min(p, 3600)
                    
                    theoretical_power = estimate_theoretical_power(wind_speed)
                    
                    features = [np.array([wind_speed, wind_direction, theoretical_power, temperature])]
                    prediction = model.predict(features)
                    output = round(prediction[0], 2)
                    
                    weather_info = f"MOCK DATA (City: {city}), Temp: {temperature}°C, Wind: {wind_speed} m/s"
                    return render_template('result.html', prediction_text=f'Predicted Energy Output: {output} kW', weather_info=weather_info)

                # Fetch weather data from OpenWeatherMap
                url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
                print(f"Requesting URL: {url}")
                response = requests.get(url)
                print(f"API Response Code: {response.status_code}")
                print(f"API Response Text: {response.text}")
                
                if response.status_code == 200:
                    data = response.json()
                    
                    wind_speed = data['wind']['speed']
                    wind_direction = data['wind']['deg']
                    temperature = data['main']['temp']
                    
                    # Theoretical power needs to be estimated or provided. 
                    # For this demo, we'll estimate it based on our simple curve used in generation
                    def estimate_theoretical_power(ws):
                        if ws < 3 or ws > 25: return 0
                        p = 3600 * ((ws - 3) / (12 - 3))**3
                        return min(p, 3600)
                    
                    theoretical_power = estimate_theoretical_power(wind_speed)
                    
                    
                    # Create DataFrame with correct column names to avoid warning
                    input_data = pd.DataFrame([[wind_speed, wind_direction, theoretical_power, temperature]], 
                                            columns=['Wind Speed (m/s)', 'Wind Direction (°)', 'Theoretical_Power_Curve (KWh)', 'Ambient Temperature (°C)'])
                    prediction = model.predict(input_data)
                    output = round(prediction[0], 2)
                    
                    weather_info = f"City: {city}, Temp: {temperature}°C, Wind: {wind_speed} m/s"
                    return render_template('result.html', prediction_text=f'Predicted Energy Output: {output} kW', weather_info=weather_info)
                else:
                    # Try to get specific error message from API
                    try:
                        error_data = response.json()
                        error_msg = error_data.get('message', 'Unknown API Error')
                    except:
                        error_msg = 'Failed to parse API error'
                    
                    full_error = f"API Error ({response.status_code}): {error_msg}"
                    return render_template('index.html', error_message=full_error)
                    
        except Exception as e:
            return render_template('index.html', error_message=f"Error: {str(e)}")

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
