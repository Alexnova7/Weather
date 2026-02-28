import pandas as pd
from datetime import datetime

def run_weather_pipeline():
    # 1. Extract: Mock weather data for Azerbaijan
    raw_weather = {
        'city': ['Baku', 'Ganja', 'Sumqayit', 'Gabala'],
        'temp_c': [18, 15, 17, 12],
        'condition': ['Sunny ', ' Cloudy', 'Windy', 'Rainy ']
    }
    df = pd.DataFrame(raw_weather)
    print(f"[{datetime.now()}] Data Extracted.")

    # 2. Transform: Clean and Format
    df['city'] = df['city'].str.upper()
    df['condition'] = df['condition'].str.strip().str.capitalize()
    df['temp_f'] = df['temp_c'] * 9/5 + 32  # Convert to Fahrenheit
    print(f"[{datetime.now()}] Data Transformed.")

    # 3. Load: Save to CSV
    df.to_csv('az_weather_report.csv', index=False)
    print(f"[{datetime.now()}] Success! Report saved as 'az_weather_report.csv'.")
    print("\n--- WEATHER REPORT ---")
    print(df)

if __name__ == "__main__":
    run_weather_pipeline()
