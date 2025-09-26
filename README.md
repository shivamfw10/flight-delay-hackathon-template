# ✈️ Flight Delay Prediction App

A complete machine learning application that predicts flight delays using historical flight data from 2013. Select a day of the week and destination airport to see the probability your flight will be delayed by more than 15 minutes.

## 🚀 Quick Start

### Option 1: Use the Run Script (Recommended)
```bash
# Install dependencies and train model
./run.sh setup

# Start API server (in terminal 1)
./run.sh api

# Start frontend server (in terminal 2)  
./run.sh frontend
```

### Option 2: Manual Steps
### Prerequisites
```bash
pip install -r requirements.txt
```

### 1. Train the Model (if needed)
```bash
cd model
python train_flight_delay_model.py
cd ..
```

### 2. Start the API Server
```bash
cd api
python app.py
cd ..
```
API will be available at: http://localhost:5000

### 3. Open the Frontend
```bash
cd frontend
python -m http.server 8080
```
Then visit: http://localhost:8080

## 📊 Project Structure

```
flight-delay-hackathon-template/
├── data/
│   ├── flights.csv          # Original flight dataset (271K+ records)
│   └── airports.csv         # Airport database (70 airports)
├── api/
│   └── app.py               # Flask API server
├── model/
│   ├── train_flight_delay_model.py # ML model training script
│   └── model.pkl            # Trained ML model
├── frontend/
│   └── index.html           # Frontend web application
└── requirements.txt         # Python dependencies
```

## 🎯 Features

- **🤖 Smart Predictions**: Random Forest ML model with 79% accuracy
- **📱 Responsive UI**: Beautiful web interface with animations
- **🔌 REST API**: Clean endpoints for integration
- **📊 70 Airports**: Comprehensive US airport database
- **⚡ Real-time**: Instant delay probability calculation
- **🎨 Visual Results**: Color-coded risk levels and probability display

## 🌟 API Endpoints

### Get Prediction
```
GET /predict?day_of_week=1&airport_id=10140
```
**Response:**
```json
{
  "airport_name": "Albuquerque International Sunport",
  "day_name": "Monday",
  "delay_probability": 0.243,
  "delay_percentage": "24.3%"
}
```

### Other Endpoints
- `GET /health` - API health check
- `GET /airports` - List all 70 available airports
- `GET /days` - Get days of the week (1=Monday, 7=Sunday)

## 🏗️ How It Works

### Data Processing
- **Dataset**: 271K+ flight records from 2013 FAA data
- **Features**: Day of week (1-7) + Destination airport ID
- **Target**: Binary delay indicator (>15 minutes = delayed)

### Machine Learning
- **Algorithm**: Random Forest Classifier
- **Training Data**: 215K flights
- **Test Accuracy**: 79.28%
- **Delay Rate**: ~21% of flights are delayed >15 minutes

### Architecture
1. **`model/train_flight_delay_model.py`** - Trains ML model and extracts airport data
2. **`api/app.py`** - Flask API server with CORS support
3. **`frontend/index.html`** - Frontend with real-time API integration

## 📈 Sample Predictions

- **Monday → Albuquerque**: 24.3% delay probability
- **Friday → Chicago O'Hare**: ~25-30% delay probability
- **Weekend → Smaller airports**: Generally lower delay rates

## 🛠️ Technologies Used

- **Python** - Data processing and ML model
- **Scikit-learn** - Random Forest classifier
- **Flask** - REST API server
- **Pandas** - Data manipulation
- **HTML/CSS/JavaScript** - Frontend interface

## 🔧 Troubleshooting

**API not starting?**
- Run `cd model && python train_flight_delay_model.py` first to generate `model/model.pkl`
- Check that `data/airports.csv` exists

**Frontend not loading data?**
- Ensure Flask API is running on port 5000
- Check browser console for CORS/network errors

**Predictions seem off?**
- Model is trained on 2013 data (historical patterns)
- 79% accuracy means some predictions will be incorrect
- Model tends to be conservative (predicts "no delay" more often)

---

*Built with ❤️ using GitHub Copilot and Machine Learning*
