# Data-Cleaning-Visualization-Project-Thiranex_1
# 🌦️ Weather Data Analysis - Data Cleaning & Visualization

## 📌 Project Overview

This project focuses on cleaning, preprocessing, analyzing, and visualizing weather data collected from major districts in Tamil Nadu using Python. The dataset contains weather-related information such as temperature, humidity, rainfall, pressure, wind speed, visibility, UV index, and weather conditions.

The main objective is to transform raw weather data into meaningful insights through data cleaning and exploratory data analysis (EDA).

---

## 🎯 Objectives

- Handle missing values in the dataset.
- Remove duplicate records.
- Detect and treat outliers.
- Perform Exploratory Data Analysis (EDA).
- Create meaningful visualizations using Seaborn and Matplotlib.
- Identify weather patterns across different districts.
- Generate statistical summaries and insights.

---

## 📂 Dataset Information

**Dataset Name:** `weather_dataset.csv`

### Dataset Features

| Column Name | Description |
|--------------|-----------------------------|
| Date | Date of weather observation |
| District | District in Tamil Nadu |
| Temperature | Temperature (°C) |
| Humidity | Relative Humidity (%) |
| WindSpeed | Wind Speed (km/h) |
| Pressure | Atmospheric Pressure (hPa) |
| Rainfall | Rainfall (mm) |
| Visibility | Visibility (km) |
| UVIndex | UV Index |
| WeatherCondition | Sunny, Cloudy, Rainy |

**Total Rows:** 30

**Total Columns:** 10

---

## 🛠️ Technologies Used

- Python 3.x
- Pandas
- NumPy
- Matplotlib
- Seaborn

---

## 📦 Required Libraries

Install the required libraries using:

```bash
pip install pandas numpy matplotlib seaborn
```

---

## 📁 Project Structure

```
Weather-Data-Analysis/
│
├── weather_dataset.csv
├── weather_analysis.py
├── cleaned_weather_dataset.csv
├── README.md
└── images/
    ├── histogram.png
    ├── scatterplot.png
    ├── countplot.png
    ├── boxplot.png
    └── heatmap.png
```

---

## ⚙️ Data Cleaning Process

The following preprocessing steps were performed:

- Checked dataset information
- Identified missing values
- Filled missing numerical values using mean
- Removed duplicate records
- Detected outliers using the IQR method
- Saved the cleaned dataset

---

## 📊 Exploratory Data Analysis (EDA)

The following visualizations were created:

### 1. Temperature Distribution (Histogram)

Displays the distribution of temperature values.

### 2. Weather Condition Count Plot

Shows the frequency of Sunny, Cloudy, and Rainy weather.

### 3. Temperature vs Humidity (Scatter Plot)

Analyzes the relationship between temperature and humidity.

### 4. Temperature by District (Box Plot)

Compares temperature variation among districts.

### 5. Correlation Heatmap

Displays the correlation between all numerical weather parameters.

---

## 📈 Numerical Summary

The project calculates:

- Average Temperature
- Maximum Temperature
- Minimum Temperature
- Average Humidity
- Average Wind Speed
- Total Rainfall
- Average Visibility
- Average Pressure

---

## 📍 Key Findings

- Thoothukudi recorded the highest total rainfall.
- Coimbatore had the highest average visibility.
- Chennai experienced consistently high humidity levels.
- Rainfall increases with humidity.
- Sunny weather was observed more frequently than rainy weather.
- Pressure remained relatively stable across all districts.

---

## 📊 Expected Project Conclusion

- Dataset cleaned successfully.
- Missing values handled.
- Duplicate rows removed.
- Outliers detected and treated.
- Weather patterns analyzed.
- Thoothukudi recorded the highest rainfall.
- Coimbatore had the best visibility.
- Chennai showed high humidity levels.
- Positive correlation observed between humidity and rainfall.
- Visual insights generated using Seaborn.

---

## 🚀 Future Improvements

- Increase dataset size.
- Include more districts.
- Add seasonal analysis.
- Predict rainfall using Machine Learning.
- Develop an interactive weather dashboard.

---

## 👨‍💻 Author

**Monika M**

Python | Data Analytics | Weather Data Analysis Project

---

## ⭐ Project Outcome

This project demonstrates practical skills in:

- Data Cleaning
- Data Preprocessing
- Exploratory Data Analysis (EDA)
- Data Visualization
- Statistical Analysis
- Storytelling with Data

The project successfully converts raw weather data into meaningful insights through Python and visualization libraries.
