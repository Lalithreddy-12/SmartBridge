import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create plots directory
if not os.path.exists('plots'):
    os.makedirs('plots')

# Load data
df = pd.read_csv('data/wind_data.csv')

# 1. Correlation Heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(df.corr(), annot=True, cmap='coolwarm', fmt='.2f')
plt.title('Feature Correlation Heatmap')
plt.tight_layout()
plt.savefig('plots/correlation_heatmap.png')
print("Saved plots/correlation_heatmap.png")

# 2. Wind Speed vs Active Power (Scatter Plot)
plt.figure(figsize=(10, 6))
sns.scatterplot(x='Wind Speed (m/s)', y='ActivePower (kW)', data=df, alpha=0.6)
plt.title('Wind Speed vs Active Power')
plt.xlabel('Wind Speed (m/s)')
plt.ylabel('Active Power (kW)')
plt.grid(True)
plt.savefig('plots/wind_speed_vs_power.png')
print("Saved plots/wind_speed_vs_power.png")

# 3. Theoretical Power vs Active Power
plt.figure(figsize=(10, 6))
sns.scatterplot(x='Theoretical_Power_Curve (KWh)', y='ActivePower (kW)', data=df, color='orange', alpha=0.6)
plt.title('Theoretical vs Actual Power')
plt.grid(True)
plt.savefig('plots/theoretical_vs_actual.png')
print("Saved plots/theoretical_vs_actual.png")

print("Visualization completed.")
