import pickle
import numpy as np
import os

# Path to model
model_path = 'Flask - Wind-Mill-Power-Prediction/power_prediction.sav'

def test_model():
    if not os.path.exists(model_path):
        print(f"FAILED: Model file not found at {model_path}")
        return

    try:
        model = pickle.load(open(model_path, 'rb'))
        print("Model loaded successfully.")
    except Exception as e:
        print(f"FAILED: Could not load model. Error: {e}")
        return

    # Test prediction
    # Features: [Wind Speed, Wind Direction, Theoretical Power, Temperature]
    # Random sample input
    input_data = [np.array([12.0, 180.0, 2000.0, 25.0])]
    
    try:
        prediction = model.predict(input_data)
        print(f"Prediction for input {input_data}: {prediction[0]:.2f} kW")
        
        if prediction[0] > 0:
            print("PASSED: Model produced a valid positive prediction.")
        else:
            print("WARNING: Model predicted <= 0, which might be correct but check logic.")
            
    except Exception as e:
        print(f"FAILED: Prediction error. Error: {e}")

if __name__ == "__main__":
    test_model()
