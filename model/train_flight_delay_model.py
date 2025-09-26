# Flight Delay Prediction Model Creation
# This script processes the flight data, trains a machine learning model, 
# and exports both the model and airport data for the API

import pandas as pd
import pickle
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score

print("Loading flight data...")
# Load the flight data
df = pd.read_csv('data/flights.csv')

print(f"Loaded {len(df)} flight records")
print("Data shape:", df.shape)

# Display basic info about the dataset
print("\nDataset Info:")
print(df.info())

print("\nFirst few rows:")
print(df.head())

# Clean the data - handle missing values
print("\nCleaning data...")
print("Missing values per column:")
print(df.isnull().sum())

# Fill missing values with 0 for delay columns
delay_columns = ['DepDelay', 'ArrDelay']
for col in delay_columns:
    if col in df.columns:
        df[col] = df[col].fillna(0)

# Remove cancelled flights for prediction model
df_clean = df[df['Cancelled'] == 0].copy()

print(f"After removing cancelled flights: {len(df_clean)} records")

# Create features and target variable
# Features: DayOfWeek (1-7) and DestAirportID 
# Target: ArrDel15 (whether arrival was delayed by more than 15 minutes)
features = ['DayOfWeek', 'DestAirportID']
target = 'ArrDel15'

# Remove rows with missing values in our feature columns
df_model = df_clean[features + [target]].dropna()

print(f"Final dataset for modeling: {len(df_model)} records")

X = df_model[features]
y = df_model[target]

print("\nFeature distribution:")
print("Day of Week distribution:")
print(X['DayOfWeek'].value_counts().sort_index())

print("\nTarget variable distribution:")
print(f"Not delayed (0): {sum(y == 0)}")
print(f"Delayed (1): {sum(y == 1)}")
print(f"Delay rate: {sum(y == 1) / len(y) * 100:.2f}%")

# Split the data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print(f"\nTraining set size: {len(X_train)}")
print(f"Test set size: {len(X_test)}")

# Train a Random Forest model
print("\nTraining Random Forest model...")
model = RandomForestClassifier(n_estimators=100, random_state=42, max_depth=10)
model.fit(X_train, y_train)

# Evaluate the model
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"\nModel Accuracy: {accuracy:.4f}")
print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Save the model
print("\nSaving model...")
with open('model.pkl', 'wb') as f:
    pickle.dump(model, f)

print("Model saved as 'model.pkl'")

# Create airports.csv with unique destination airports
print("\nCreating airports list...")
airports = df[['DestAirportID', 'DestAirportName']].drop_duplicates()
airports = airports.sort_values('DestAirportName')

# Clean airport names (remove any trailing whitespace)
airports['DestAirportName'] = airports['DestAirportName'].str.strip()

print(f"Found {len(airports)} unique airports")

# Save airports to CSV
airports.to_csv('../data/airports.csv', index=False, header=['AirportID', 'AirportName'])
print("Airports saved as '../data/airports.csv'")

print("\nSample of airports:")
print(airports.head(10))

# Test the model with a sample prediction
print("\nTesting model with sample predictions...")
sample_predictions = []
for day in range(1, 8):  # Days 1-7
    # Use the first airport ID as an example
    airport_id = airports.iloc[0]['DestAirportID']
    prob = model.predict_proba([[day, airport_id]])[0]
    sample_predictions.append({
        'day': day,
        'airport_id': airport_id,
        'airport_name': airports.iloc[0]['DestAirportName'],
        'prob_no_delay': prob[0],
        'prob_delay': prob[1]
    })

print("\nSample predictions for different days (using first airport):")
for pred in sample_predictions:
    print(f"Day {pred['day']}: {pred['prob_delay']:.3f} probability of delay")

print("\n✅ Model creation complete!")
print("Files created:")
print("- model/model.pkl (trained machine learning model)")
print("- data/airports.csv (list of airports for the API)")