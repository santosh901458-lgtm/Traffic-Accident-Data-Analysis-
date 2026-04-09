# ==============================
# Traffic Accident Data Analysis
# (Fixed - No File Required)
# ==============================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# ------------------------------
# Step 1: Create Sample Dataset
# ------------------------------
data = {
    'Area': ['Urban', 'Rural', 'Urban', 'Urban', 'Rural', 'Urban', 'Rural', 'Urban'],
    'Weather': ['Rainy', 'Clear', 'Fog', 'Clear', 'Rainy', 'Fog', 'Clear', 'Rainy'],
    'Time': ['08:30', '14:20', '19:10', '10:15', '22:00', '07:45', '16:30', '18:00'],
    'Severity': ['High', 'Low', 'Medium', 'Low', 'High', 'Medium', 'Low', 'High'],
    'Speed': [60, 40, 50, 45, 70, 55, 35, 65]
}

df = pd.DataFrame(data)

print("Dataset Loaded Successfully!\n")
print(df.head())

# ------------------------------
# Step 2: Data Cleaning
# ------------------------------
df.drop_duplicates(inplace=True)

# ------------------------------
# Step 3: Basic Info
# ------------------------------
print("\nDataset Info:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

# ------------------------------
# Step 4: Accidents by Area
# ------------------------------
area_counts = df['Area'].value_counts()

plt.figure()
area_counts.plot(kind='bar')
plt.title("Accidents by Area")
plt.xlabel("Area")
plt.ylabel("Number of Accidents")
plt.show()

# ------------------------------
# Step 5: Accidents by Weather
# ------------------------------
weather_counts = df['Weather'].value_counts()

plt.figure()
weather_counts.plot(kind='pie', autopct='%1.1f%%')
plt.title("Accidents by Weather")
plt.show()

# ------------------------------
# Step 6: Accidents by Time
# ------------------------------
df['Hour'] = pd.to_datetime(df['Time']).dt.hour

plt.figure()
df['Hour'].value_counts().sort_index().plot(kind='line')
plt.title("Accidents by Hour")
plt.xlabel("Hour")
plt.ylabel("Number of Accidents")
plt.show()

# ------------------------------
# Step 7: Severity Analysis
# ------------------------------
severity_counts = df['Severity'].value_counts()

plt.figure()
severity_counts.plot(kind='bar')
plt.title("Severity Distribution")
plt.xlabel("Severity")
plt.ylabel("Count")
plt.show()

# ------------------------------
# Step 8: Correlation
# ------------------------------
numeric_df = df.select_dtypes(include=np.number)

plt.figure()
corr = numeric_df.corr()
plt.imshow(corr, interpolation='none')
plt.colorbar()
plt.xticks(range(len(corr)), corr.columns, rotation=90)
plt.yticks(range(len(corr)), corr.columns)
plt.title("Correlation Heatmap")
plt.show()

# ------------------------------
# Step 9: Insights
# ------------------------------
print("\n--- Key Insights ---")
print("Most accident-prone area:", df['Area'].value_counts().idxmax())
print("Most common weather:", df['Weather'].value_counts().idxmax())
print("Most frequent severity:", df['Severity'].value_counts().idxmax())

print("\nAnalysis Completed Successfully!")