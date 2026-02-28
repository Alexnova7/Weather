# 🌤️ Azerbaijan Weather ETL Pipeline

A compact Python tool that processes weather data for major cities in Azerbaijan. This project demonstrates basic data transformation and reporting using **Pandas**.

---

### 📂 File Structure
- **weather_az.py**: The main ETL script.
- **az_weather_report.csv**: The final output report (generated after run).

---

### ⚙️ How It Works
1. **Extract**: Collects temperature and weather conditions for Baku, Ganja, Sumqayit, and Gabala.
2. **Transform**: 
   - Normalizes city names to uppercase.
      - Cleans up text formatting for weather conditions.
         - Calculates temperature in **Fahrenheit** for international standards.
         3. **Load**: Exports the processed data into a clean CSV file.

         ---

         ### 🚀 Quick Start

         **1. Install dependencies:**
         ```bash
         pip install pandas
         
### 📊 How it Looks
| City | Temp (C) | Condition | Temp (F) |
| :--- | :--- | :--- | :--- |
| BAKU | 18 | Sunny | 64.4 |
| GANJA | 15 | Cloudy | 59.0 |
| SUMQAYIT | 17 | Windy | 62.6 |
| GABALA | 12 | Rainy | 53.6 |
