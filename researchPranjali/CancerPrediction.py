import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load datasets
patient_data = pd.read_csv('PatientData.csv')
drug_data = pd.read_csv('CancerData.csv')

# Rename 'samples' to 'Patient_ID' if necessary
if 'samples' in patient_data.columns:
    patient_data.rename(columns={'samples': 'Patient_ID'}, inplace=True)

# Display dataset columns to verify
print("Patient Data Columns:", patient_data.columns)
print("Drug Data Columns:", drug_data.columns)

# Ensure common column exists before merging
if 'Patient_ID' in patient_data.columns and 'Patient_ID' in drug_data.columns:
    merged_data = patient_data.merge(drug_data, on='Patient_ID', how='inner')
else:
    print("Error: 'Patient_ID' column missing in one of the datasets.")
    exit()

# Check if 'Cancer_Type' exists after merging
if 'Cancer_Type' not in merged_data.columns:
    print("Error: 'Cancer_Type' column is missing from the merged dataset.")
    exit()

# Preprocessing blood data
X = merged_data.drop(columns=['Cancer_Type', 'Patient_ID'])  # Features
y = merged_data['Cancer_Type']  # Target

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.2, random_state=42)

# Train a model for Cancer Classification
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)
y_pred = clf.predict(X_test)

print("Cancer Classification Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

# Drug Prediction Model (Assuming Cancer Type -> Drug Response mapping)
if 'Recommended_Drug' in drug_data.columns:
    X_drug = merged_data.drop(columns=['Recommended_Drug', 'Patient_ID'])
    y_drug = merged_data['Recommended_Drug']

    X_train_drug, X_test_drug, y_train_drug, y_test_drug = train_test_split(X_drug, y_drug, test_size=0.2, random_state=42)

    clf_drug = RandomForestClassifier(n_estimators=100, random_state=42)
    clf_drug.fit(X_train_drug, y_train_drug)
    y_pred_drug = clf_drug.predict(X_test_drug)

    print("Drug Recommendation Accuracy:", accuracy_score(y_test_drug, y_pred_drug))
    print(classification_report(y_test_drug, y_pred_drug))
else:
    print("Error: 'Recommended_Drug' column missing in CancerData.csv")
