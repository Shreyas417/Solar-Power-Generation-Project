# Solar Power Generation
#Business Problem : Manual ispection limitations lead to undetected defects, decreasing energy production and systems
#Business Objectives : Maximize energy production and system relaibility through efficient defect detection.
#Business Success Criteria : Increase in energy production efficiently by at least 10% and improvement in system reliability with a 20% reduction in downtime.
#Economic Success Criteria : Reduction in maintenance costa by 15% and increase in return on investment by 20% through improved efficiency.
    
    
import pandas as pd
import numpy as np
from sklearn.impute import KNNImputer
from scipy.stats import kurtosis, skew, mode
from statsmodels.tsa.stattools import adfuller, kpss
import seaborn as sns
from scipy import stats
import matplotlib.pyplot as plt
from scipy.stats.mstats import winsorize
from feature_engine.outliers import Winsorizer
from scipy.stats import skew, kurtosis
from sqlalchemy import create_engine 
from urllib.parse import quote_plus

# Load the dataset
df = pd.read_csv(r"D:\Second project@360\New Dataset\GPVS_Faults_Final.csv")

# Connect to MySQL database
user = 'newuser1'
pw= 'Shreyas@123'
pw= quote_plus(pw)
db= 'Solar_db'
engine = create_engine(f"mysql+pymysql://{user}:{pw}@localhost/{db}")

# Replace the problematic column name with a suitable one
df.rename(columns={'Defective/Non Defective ': 'Defective_Non_Defective'}, inplace=True)

# Push DataFrame to MySQL database
df.to_sql('gpvsfaults', con = engine, if_exists = 'replace', chunksize = 1000, index = False)

# Checking data types
print(df.dtypes)

df.head()

# Display basic information about the dataset
df.info()

# Summary statistics
df.describe()

#Check Null Values
df.isna().sum()

#Check Duplicate Values
df.duplicated().sum()

# Calculate mean for each column
mean_values = df.mean()

# Calculate median for each column
median_values = df.median()

# Calculate mode for each column
mode_values = df.mode().iloc[0]  # Get the first mode in case of multiple modes

# Variance and Standard Deviation
variance = df.var()
std_deviation = df.std()
print("\nVariance:")
print(variance)
print("\nStandard Deviation:")
print(std_deviation)

# Calculate skewness for each column
skewness_values = df.skew()

# Calculate kurtosis for each column
kurtosis_values = df.kurt()

# Display the calculated statistical insights
print("Mean Values:")
print(mean_values)
print("\nMedian Values:")
print(median_values)
print("\nMode Values:")
print(mode_values)
print("\nSkewness Values:")
print(skewness_values)
print("\nKurtosis Values:")
print(kurtosis_values)

# Range
range_values = df.max() - df.min()
print("\nRange:")
print(range_values)

# Data Preprocessing 
# Check for duplicates
duplicate_rows = df[df.duplicated()]
if not duplicate_rows.empty:
    print("Duplicate rows found:\n", duplicate_rows)
else:
    print("No duplicate rows found.")

# Check for missing values
missing_values = df.isnull().sum()
print("\nMissing Values:")
print(missing_values)

# Handling missing values
# Drop rows with missing values and assign the result to data_cleaned
data_cleaned = df.dropna()

# Removing duplicates
data_cleaned.drop_duplicates(inplace=True)

# Handling outliers (example: using z-score)
from scipy import stats

# Define a function to remove outliers based on z-score
def remove_outliers_zscore(df, threshold=3):
    z_scores = stats.zscore(df)
    abs_z_scores = abs(z_scores)
    filtered_entries = (abs_z_scores < threshold).all(axis=1)
    return df[filtered_entries]

# Removing outliers from numerical columns (assuming 'value' as numerical column)
data_cleaned_numeric = data_cleaned.select_dtypes(include=['number'])
data_cleaned_no_outliers = remove_outliers_zscore(data_cleaned_numeric)

# Display the first few rows after preprocessing
print("\nDataframe after preprocessing:")
print(data_cleaned_no_outliers.head())

# Save the cleaned data to a new CSV file
cleaned_file_path = r"D:/Second project@360/New Dataset/GPVS_Faults_Final/cleaned_data.csv"
data_cleaned_no_outliers.to_csv(cleaned_file_path, index=False)
print("\nCleaned data saved to:", cleaned_file_path)

import os

# Ensure the directory exists or create it
directory = r"D:/Second project@360/New Dataset/GPVS_Faults_Final"
if not os.path.exists(directory):
    os.makedirs(directory)

# Specify the file path for the new CSV file
cleaned_file_path = os.path.join(directory, "cleaned_data.csv")

# Save the cleaned data to a new CSV file
data_cleaned_no_outliers.to_csv(cleaned_file_path, index=False)
print("\nCleaned data saved to:", cleaned_file_path)

fig, axes = plt.subplots(5, 3, figsize=(40, 40))
for i, ax in enumerate(axes.flatten()):
    if i < len(df.columns):
        sns.boxplot(df[df.columns[i]], ax=ax)
        ax.set_title(df.columns[i])
plt.tight_layout()
plt.show()

z_scores = stats.zscore(df)

threshold=3.5
outliers = (abs(z_scores) > threshold).any(axis=1)

df[outliers].count()

from feature_engine.outliers import Winsorizer

# Check for missing values and handle them
missing_values = df[['Time', 'Ipv', 'Vpv', 'Vdc', 'ia', 'ib', 'ic', 'va', 'vb', 'vc', 'Iabc', 'If', 'Vabc', 'Vf']].isnull().sum()
print(missing_values)

# Fill missing values (if needed)
df.fillna(df.mean(), inplace=True)

# Apply Winsorizer
winsor_iqr = Winsorizer(capping_method='iqr', tail='both', fold=1.5, variables=['Time', 'Ipv', 'Vpv', 'Vdc', 'ia', 'ib', 'ic', 'va', 'vb', 'vc', 'Iabc', 'If', 'Vabc', 'Vf'])
data = winsor_iqr.fit_transform(df[['Time', 'Ipv', 'Vpv', 'Vdc', 'ia', 'ib', 'ic', 'va', 'vb', 'vc', 'Iabc', 'If', 'Vabc', 'Vf']])
###############################

z_scores = stats.zscore(data)

threshold=3.5
outliers = (abs(z_scores) > threshold).any(axis=1)

data[outliers].count()

fig, axes = plt.subplots(5, 3, figsize=(40, 40))
for i, ax in enumerate(axes.flatten()):
    if i < len(data.columns):
        sns.boxplot(data[data.columns[i]], ax=ax)
        ax.set_title(data.columns[i])
plt.tight_layout()
plt.show()


#AutoEDA
import pandas as pd

df = pd.read_csv(r"D:\Second project@360\New Dataset\GPVS_Faults_Final.csv")
import sweetviz as sv

# Analyze the dataset using Sweetviz
s = sv.analyze(df)

# Generate the report
s.show_html()

# Auto EDA with D-Tale
import dtale

# Create a D-Tale instance with the dataframe
d = dtale.show(df)

# Display the D-Tale instance in the browser
d.open_browser()


