import pandas as pd
import numpy as np

# Set random seed for reproducibility
np.random.seed(42)

# Generate 1000 data points
n_samples = 1000

# Feature generation
# Wind speed in m/s (typically 0 to 25 m/s)
wind_speed = np.random.uniform(0, 25, n_samples)

# Wind directions in degrees (0 to 360)
wind_direction = np.random.uniform(0, 360, n_samples)

# Ambient Temperature in Celsius (-10 to 40)
temperature = np.random.uniform(-10, 40, n_samples)

# Theoretical Power Curve:
# Typical wind turbines have a cut-in speed around 3-4 m/s, rated speed around 12-15 m/s, and cut-out speed around 25 m/s.
# We'll use a simplified logistic function-like curve to model the theoretical power.
def theoretical_power(ws):
    if ws < 3:
        return 0
    elif ws > 25:
        return 0
    else:
        # Simplified power curve model (cubic relationship roughly until rated speed)
        # Power ~ v^3
        # Max power around 3600 kW
        p = 3600 * ((ws - 3) / (12 - 3))**3
        return min(p, 3600) + np.random.normal(0, 50) # Adding a bit of noise to curve

theoretical_power_curve = np.array([theoretical_power(ws) for ws in wind_speed])
# Ensure theoretical power is non-negative
theoretical_power_curve = np.maximum(theoretical_power_curve, 0)


# Active Power (Target)
# Real active power is close to theoretical but affected by other efficiencies and losses.
# We'll add some noise and dependency on temperature (efficiency might drop slightly with heat).
efficiency_loss = (temperature - 15) * 2 # Random efficiency factor based on temp deviation from 15C
noise = np.random.normal(0, 100, n_samples)

active_power = theoretical_power_curve - efficiency_loss + noise
active_power = np.maximum(active_power, 0) # Power cannot be negative

# Create DataFrame
data = pd.DataFrame({
    'Wind Speed (m/s)': wind_speed,
    'Wind Direction (°)': wind_direction,
    'Theoretical_Power_Curve (KWh)': theoretical_power_curve, 
    'ActivePower (kW)': active_power
})

# Rename temperature column to match common datasets or add it if needed
# The user prompt mentions "Environmental conditions", so let's check what exactly usually is used.
# Usually: Date/Time, LV ActivePower (kW), Wind Speed (m/s), Theoretical_Power_Curve (KWh), Wind Direction (°)

# Let's adjust to match a standard format closer to what might be expected (e.g., the T1.csv dataset often found online)
# It usually has 'Date/Time', 'LV ActivePower (kW)', 'Wind Speed (m/s)', 'Theoretical_Power_Curve (KWh)', 'Wind Direction (°)'

# For simplicity, we will stick to the features we generated but maybe reorder/rename slightly to match intuition
data['Ambient Temperature (°C)'] = temperature # Adding temperature explicitly as asked by user ("weather conditions")

# Save to CSV
csv_path = 'data/wind_data.csv'
data.to_csv(csv_path, index=False)
print(f"Dataset generated and saved to {csv_path}")
print(data.head())
