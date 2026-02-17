# Weather-Based Prediction of Wind Turbine Energy Output

## Project Overview
This project applies Artificial Intelligence to predict the energy output of a wind turbine based on weather conditions. It provides a robust solution for energy companies, grid operators, and maintenance teams to optimize energy production and distribution.

The solution includes:
1.  **Machine Learning Model**: A Random Forest Regressor trained on wind and weather data.
2.  **Web Application**: A Flask-based UI for real-time predictions.
3.  **API Integration**: Live weather data fetching using OpenWeatherMap.
4.  **Data Analysis**: Visualization of feature correlations and power curves.

## Scenarios Addressed
*   **Energy Forecasting**: Accurately predicts power output (kW) based on weather forecasts.
*   **Maintenance Planning**: Helps identify low-wind periods suitable for turbine maintenance.
*   **Grid Integration**: Assist grid operators in balancing load by predicting wind energy availability.

## Project Structure
```
SmartBridge/
├── Document/
│   └── Project_Documentation.pdf   # Generated Project Report
├── Project_Files/                  # Source Code & Artifacts
│   ├── data/
│   │   └── wind_data.csv           # Synthetic dataset
│   ├── windApp.py                  # Main Flask Application
│   ├── power_prediction.sav        # Trained ML Model
│   ├── plots/                      # Generated visualizations
│   ├── static/                     # CSS & Assets
│   ├── templates/                  # HTML Templates
│   ├── generate_data.py            # Data generation script
│   ├── wind_turbine_energy_prediction.py # Model training script
│   ├── visualization.py            # Visualization script
│   ├── compare_models.py           # Model comparison script
│   ├── test_model.py               # Verification script
│   └── generate_pdf_report.py      # PDF Generation script
└── README.md
```

## Prerequisites
*   Python 3.x
*   Anaconda (optional, but recommended)

**Required Libraries:**
```bash
pip install numpy pandas scikit-learn flask matplotlib seaborn requests
```

## How to Run

### 1. Data Generation & Training (Optional)
If you want to regenerate the data or retrain the model:
```bash
cd "Project_Files"

# Generate Dataset
python generate_data.py

# Train Model
python wind_turbine_energy_prediction.py
```

### 2. Visualize Data
To see heatmaps and power curve plots:
```bash
cd "Project_Files"
python visualization.py
```
Check the `Project_Files/plots/` folder for the images.

### 3. Run the Web Application
Start the Flask server:
```bash
cd "Project_Files"
python windApp.py
```
*(Note: Ensure templates and static folders are in the correct location relative to the script)*
*   Open your browser and go to `http://127.0.0.1:5000`.

## Features
*   **Manual Input**: Enter Wind Speed, Direction, and Temperature manually to test specific scenarios.
*   **Live Weather API**: Enter a City Name (and your OpenWeatherMap API Key) to fetch real-time conditions and predict current energy output.
*   **Interactive UI**: Clean, modern interface with instant feedback.

## Model Performance
*   **Algorithm**: Random Forest Regressor
*   **Accuracy (R2 Score)**: ~99% on synthetic test data.
*   **Comparison**: Outperformed Linear Regression in handling non-linear power curve relationships.