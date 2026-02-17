from fpdf import FPDF
import os

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 12)
        self.cell(0, 10, 'SmartBridge: Wind Mill Power Prediction', 0, 1, 'C')
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Page {self.page_no()}', 0, 0, 'C')

    def chapter_title(self, title):
        self.set_font('Arial', 'B', 14)
        self.cell(0, 10, title, 0, 1, 'L')
        self.ln(5)

    def chapter_body(self, body):
        self.set_font('Arial', '', 11)
        self.multi_cell(0, 8, body)
        self.ln()

    def add_code_block(self, code):
        self.set_font('Courier', '', 9)
        self.set_fill_color(240, 240, 240)
        # Handle unicode characters that Latin-1 might miss
        try:
             code = code.encode('latin-1', 'replace').decode('latin-1')
        except:
             pass
        self.multi_cell(0, 5, code, 0, 'L', False)
        self.ln()
        
    def add_code_file(self, content):
        self.set_font('Courier', '', 8)
        # Split into lines to avoid huge blocks
        lines = content.split('\n')
        # Add simple pagination logic if needed
        for line in lines:
            line = line.replace('\t', '    ')
            try:
                line = line.encode('latin-1', 'replace').decode('latin-1')
            except:
                pass
            self.cell(0, 4, line, 0, 1)

pdf = FPDF()
pdf.add_page()
pdf.set_auto_page_break(auto=True, margin=15)

# Title Page
pdf.set_font('Arial', 'B', 24)
pdf.ln(50)
pdf.cell(0, 10, 'Project Documentation', 0, 1, 'C')
pdf.ln(10)
pdf.set_font('Arial', '', 16)
pdf.cell(0, 10, 'Wind Turbine Energy Output Prediction', 0, 1, 'C')
pdf.ln(20)

# 1. Project Overview
pdf.add_page()
pdf.set_font('Arial', 'B', 14)
pdf.cell(0, 10, '1. Project Overview', 0, 1, 'L')
pdf.ln(5)
pdf.set_font('Arial', '', 11)
overview_text = """This project applies Artificial Intelligence to predict the energy output of a wind turbine based on weather conditions. It provides a robust solution for energy companies and grid operators to optimize energy production.

Key Features:
- Machine Learning Model: Random Forest Regressor trained on wind/weather data.
- Web Application: Flask-based UI for real-time predictions.
- API Integration: Live weather data fetching using OpenWeatherMap.
- Data Analysis: Visualization of feature correlations and power curves."""
pdf.multi_cell(0, 6, overview_text)

# 2. Project Structure
pdf.ln(10)
pdf.set_font('Arial', 'B', 14)
pdf.cell(0, 10, '2. Project Structure', 0, 1, 'L')
pdf.ln(5)
pdf.set_font('Courier', '', 10)
structure_text = """
SmartBridge/Project Files/
  |-- Flask - Wind-Mill-Power-Prediction/
  |     |-- windApp.py (Main Application)
  |     |-- power_prediction.sav (Trained Model)
  |-- data/
  |     |-- wind_data.csv
  |-- plots/
  |-- wind_turbine_energy_prediction.py (Model Training)
  |-- visualization.py (Data Visualization)
  |-- generate_data.py
  |-- compare_models.py
  |-- test_model.py
"""
pdf.multi_cell(0, 5, structure_text)

# 3. Code Analysis
pdf.add_page()
pdf.set_font('Arial', 'B', 14)
pdf.cell(0, 10, '3. Code Analysis', 0, 1, 'L')
pdf.ln(5)

files_to_analyze = [
    {
        'name': 'Model Training (wind_turbine_energy_prediction.py)',
        'path': 'wind_turbine_energy_prediction.py',
        'desc': 'Script to train the Random Forest Regressor model using scikit-learn. It loads data, preprocesses it, trains the model, and saves it as a .sav file.'
    },
    {
        'name': 'Flask Application (windApp.py)',
        'path': os.path.join('Flask - Wind-Mill-Power-Prediction', 'windApp.py'),
        'desc': 'The web server entry point. It defines routes for the home page and prediction endpoint. It handles both manual input and OpenWeatherMap API calls.'
    },
    {
        'name': 'Visualization (visualization.py)',
        'path': 'visualization.py',
        'desc': 'Generates plots to visualize data relationships, such as Correlation Heatmaps and Wind Speed vs Power curves.'
    }
]

for item in files_to_analyze:
    pdf.set_font('Arial', 'B', 12)
    pdf.cell(0, 10, f"File: {item['name']}", 0, 1, 'L')
    pdf.set_font('Arial', '', 11)
    pdf.multi_cell(0, 6, item['desc'])
    pdf.ln(5)
    
    if os.path.exists(item['path']):
        try:
            with open(item['path'], 'r', encoding='utf-8') as f:
                content = f.read()
            pdf.set_font('Arial', 'I', 10)
            pdf.cell(0, 8, "Source Code:", 0, 1)
            pdf.set_font('Courier', '', 7)
            
            # Basic sanitization for latin-1
            content = content.replace("’", "'").replace("“", '"').replace("”", '"')
            
            # Print line by line to handle page breaks better
            for line in content.split('\n'):
                 # forceful latin-1 encoding
                 try:
                     encoded_line = line.encode('latin-1', 'replace').decode('latin-1')
                 except:
                     encoded_line = line
                 pdf.cell(0, 3, encoded_line, 0, 1)
                 
        except Exception as e:
            pdf.cell(0, 10, f"Error reading file: {str(e)}", 0, 1)
    else:
         pdf.cell(0, 10, f"File not found at path: {item['path']}", 0, 1)
    
    pdf.add_page()

# Save PDF
output_path = 'Project_Documentation.pdf'
pdf.output(output_path)
print(f"PDF generated successfully: {output_path}")
