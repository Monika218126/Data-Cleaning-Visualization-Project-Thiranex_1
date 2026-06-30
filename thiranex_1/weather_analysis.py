import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

# Load the dataset
df = pd.read_csv("weather_dataset.csv")

# ============================================
# DATA CLEANING
# ============================================
print("=" * 60)
print("DATA CLEANING REPORT")
print("=" * 60)
print(f"✓ Total records: {len(df)}")
print(f"✓ Missing values: {df.isnull().sum().sum()}")
print(f"✓ Duplicate rows: {df.duplicated().sum()}")
print(f"✓ Unique cities: {df['District'].nunique()}")

# ============================================
# KEY INSIGHTS - CITY BY CITY
# ============================================
print("\n" + "=" * 60)
print("CITY-SPECIFIC INSIGHTS")
print("=" * 60)

city_summary = df.groupby('District').agg({
    'Rainfall': ['sum', 'max', 'mean'],
    'Humidity': ['max', 'min', 'mean'],
    'Temperature': ['max', 'min', 'mean'],
    'UVIndex': ['max', 'mean'],
    'Visibility': ['min', 'mean'],
    'WeatherCondition': lambda x: (x == 'Rainy').sum()
}).round(2)

print("\n📍 RAINFALL ANALYSIS")
print("-" * 60)
for city in df['District'].unique():
    city_data = df[df['District'] == city]
    total_rain = city_data['Rainfall'].sum()
    max_rain = city_data['Rainfall'].max()
    rainy_days = (city_data['WeatherCondition'] == 'Rainy').sum()
    print(f"{city:20} | Total: {total_rain}mm | Max day: {max_rain}mm | Rainy days: {rainy_days}")

print("\n💧 HUMIDITY ANALYSIS")
print("-" * 60)
humidity_by_city = df.groupby('District')['Humidity'].agg(['max', 'min', 'mean']).round(1)
humidity_by_city = humidity_by_city.sort_values('max', ascending=False)
for city, row in humidity_by_city.iterrows():
    max_humid_date = df[(df['District'] == city) & (df['Humidity'] == row['max'])]['Date'].values[0]
    print(f"{city:20} | Max: {row['max']:.0f}% ({max_humid_date}) | Avg: {row['mean']:.1f}%")

print("\n☀️  UV INDEX ANALYSIS")
print("-" * 60)
uv_by_city = df.groupby('District')['UVIndex'].agg(['max', 'mean']).round(1)
uv_by_city = uv_by_city.sort_values('max', ascending=False)
for city, row in uv_by_city.iterrows():
    max_uv_date = df[(df['District'] == city) & (df['UVIndex'] == row['max'])]['Date'].values[0]
    print(f"{city:20} | Max UV: {row['max']:.0f} ({max_uv_date}) | Avg: {row['mean']:.1f}")

print("\n🌡️  TEMPERATURE ANALYSIS")
print("-" * 60)
temp_by_city = df.groupby('District')['Temperature'].agg(['max', 'min', 'mean']).round(1)
temp_by_city = temp_by_city.sort_values('max', ascending=False)
for city, row in temp_by_city.iterrows():
    print(f"{city:20} | Max: {row['max']:.0f}°C | Min: {row['min']:.0f}°C | Avg: {row['mean']:.1f}°C")

# ============================================
# EXTREME EVENTS
# ============================================
print("\n" + "=" * 60)
print("EXTREME WEATHER EVENTS")
print("=" * 60)

print("\n🌧️  HIGHEST RAINFALL RECORDS:")
top_rainfall = df.nlargest(5, 'Rainfall')[['Date', 'District', 'Rainfall', 'WeatherCondition']]
for idx, row in top_rainfall.iterrows():
    print(f"   {row['Date']} | {row['District']:20} | {row['Rainfall']}mm")

print("\n💧 HIGHEST HUMIDITY RECORDS:")
top_humidity = df.nlargest(5, 'Humidity')[['Date', 'District', 'Humidity']]
for idx, row in top_humidity.iterrows():
    print(f"   {row['Date']} | {row['District']:20} | {row['Humidity']}%")

print("\n☀️  HIGHEST UV INDEX RECORDS:")
top_uv = df.nlargest(5, 'UVIndex')[['Date', 'District', 'UVIndex', 'WeatherCondition']]
for idx, row in top_uv.iterrows():
    print(f"   {row['Date']} | {row['District']:20} | UV Index: {row['UVIndex']}")

# ============================================
# VISUALIZATIONS
# ============================================
plt.style.use('seaborn-v0_8-darkgrid')
fig = plt.figure(figsize=(18, 14))

# 1. Rainfall by City (Bar Chart)
ax1 = plt.subplot(3, 3, 1)
rainfall_city = df.groupby('District')['Rainfall'].sum().sort_values(ascending=False)
colors = ['#d73027' if x > 60 else '#fee090' if x > 30 else '#91bfdb' for x in rainfall_city.values]
rainfall_city.plot(kind='barh', ax=ax1, color=colors)
ax1.set_title('Total Rainfall by City (mm)', fontsize=12, fontweight='bold')
ax1.set_xlabel('Rainfall (mm)')
for i, v in enumerate(rainfall_city.values):
    ax1.text(v, i, f' {v:.0f}mm', va='center')

# 2. Max Humidity by City
ax2 = plt.subplot(3, 3, 2)
humidity_max = df.groupby('District')['Humidity'].max().sort_values(ascending=False)
colors_humid = ['#a50026' if x > 85 else '#fc8d59' if x > 75 else '#91bfdb' for x in humidity_max.values]
humidity_max.plot(kind='barh', ax=ax2, color=colors_humid)
ax2.set_title('Maximum Humidity by City (%)', fontsize=12, fontweight='bold')
ax2.set_xlabel('Humidity (%)')
for i, v in enumerate(humidity_max.values):
    ax2.text(v, i, f' {v:.0f}%', va='center')

# 3. UV Index Comparison
ax3 = plt.subplot(3, 3, 3)
uv_max = df.groupby('District')['UVIndex'].max().sort_values(ascending=False)
colors_uv = ['#d73027' if x >= 9 else '#fee090' if x >= 7 else '#91bfdb' for x in uv_max.values]
uv_max.plot(kind='barh', ax=ax3, color=colors_uv)
ax3.set_title('Maximum UV Index by City', fontsize=12, fontweight='bold')
ax3.set_xlabel('UV Index')
for i, v in enumerate(uv_max.values):
    ax3.text(v, i, f' {v:.0f}', va='center')

# 4. Rainfall vs Humidity Scatter
ax4 = plt.subplot(3, 3, 4)
scatter = ax4.scatter(df['Rainfall'], df['Humidity'], c=df['UVIndex'], 
                      cmap='RdYlBu_r', s=100, alpha=0.6, edgecolors='black')
ax4.set_xlabel('Rainfall (mm)', fontsize=10)
ax4.set_ylabel('Humidity (%)', fontsize=10)
ax4.set_title('Rainfall vs Humidity (colored by UV Index)', fontsize=12, fontweight='bold')
plt.colorbar(scatter, ax=ax4, label='UV Index')

# 5. Temperature Distribution by City
ax5 = plt.subplot(3, 3, 5)
df.boxplot(column='Temperature', by='District', ax=ax5)
ax5.set_title('Temperature Distribution by City', fontsize=12, fontweight='bold')
ax5.set_xlabel('City')
ax5.set_ylabel('Temperature (°C)')
plt.sca(ax5)
plt.xticks(rotation=45, ha='right')

# 6. Weather Condition Frequency
ax6 = plt.subplot(3, 3, 6)
weather_count = df['WeatherCondition'].value_counts()
colors_weather = ['#d73027', '#fee090', '#91bfdb']
ax6.pie(weather_count.values, labels=weather_count.index, autopct='%1.1f%%',
        colors=colors_weather[:len(weather_count)], startangle=90)
ax6.set_title('Weather Condition Distribution', fontsize=12, fontweight='bold')

# 7. Rainfall Timeline by City
ax7 = plt.subplot(3, 3, 7)
for city in df['District'].unique():
    city_data = df[df['District'] == city].sort_values('Date')
    ax7.plot(range(len(city_data)), city_data['Rainfall'].values, marker='o', label=city, linewidth=2)
ax7.set_title('Rainfall Trend Over Time (by City)', fontsize=12, fontweight='bold')
ax7.set_xlabel('Date Sequence')
ax7.set_ylabel('Daily Rainfall (mm)')
ax7.legend(fontsize=8, loc='upper right')
ax7.grid(True, alpha=0.3)

# 8. Humidity Heatmap by City
ax8 = plt.subplot(3, 3, 8)
humidity_pivot = df.pivot_table(values='Humidity', index='District', aggfunc='mean')
humidity_pivot = humidity_pivot.sort_values('Humidity', ascending=False)
sns.heatmap(humidity_pivot, annot=True, fmt='.1f', cmap='YlOrRd', ax=ax8, cbar_kws={'label': 'Avg Humidity %'})
ax8.set_title('Average Humidity by City (Heatmap)', fontsize=12, fontweight='bold')

# 9. Days with Rainy Weather by City
ax9 = plt.subplot(3, 3, 9)
rainy_days = df[df['WeatherCondition'] == 'Rainy'].groupby('District').size().sort_values(ascending=False)
colors_rain = ['#d73027' if x >= 3 else '#fee090' if x >= 2 else '#91bfdb' for x in rainy_days.values]
rainy_days.plot(kind='barh', ax=ax9, color=colors_rain)
ax9.set_title('Days with Rainy Weather by City', fontsize=12, fontweight='bold')
ax9.set_xlabel('Number of Rainy Days')
for i, v in enumerate(rainy_days.values):
    ax9.text(v, i, f' {v} days', va='center')

plt.tight_layout()
plt.savefig('weather_analysis_detailed.png', dpi=300, bbox_inches='tight')
print("\n✓ Visualization saved as 'weather_analysis_detailed.png'")

# ============================================
# GENERATE DETAILED REPORT CSV
# ============================================
print("\n" + "=" * 60)
print("DETAILED CITY-WISE SUMMARY TABLE")
print("=" * 60)

summary_table = df.groupby('District').agg({
    'Rainfall': ['sum', 'max', 'mean'],
    'Humidity': ['max', 'mean', 'min'],
    'Temperature': ['max', 'mean', 'min'],
    'UVIndex': ['max', 'mean'],
    'Visibility': ['min', 'mean']
}).round(2)

summary_table.to_csv('city_weather_summary.csv')
print("✓ Summary table saved as 'city_weather_summary.csv'")

plt.show()