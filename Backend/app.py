

from flask import Flask, request, jsonify
from flask_cors import CORS
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

app = Flask(__name__)
CORS(app)  # Allows frontend (Live Server) to connect

# === Step 1: Sample dataset for training ===
data = {
    "age": [25, 50, 30, 45, 60],
    "bp": [120, 140, 130, 150, 135],
    "sugar": [90, 150, 100, 160, 110],
    "cholesterol": [180, 220, 200, 240, 210],
    "fever": [1, 1, 0, 0, 1],
    "cough": [1, 0, 1, 0, 1],
    "fatigue": [1, 0, 1, 0, 1],
    "nausea": [0, 1, 0, 1, 1],
    "headache": [0, 1, 1, 0, 1],
    "breath": [0, 1, 0, 1, 1],
    "disease": ["Flu", "Heart Disease", "Cold", "Heart Disease", "Flu"]
}

df = pd.DataFrame(data)

# === Step 2: Train Random Forest model ===
X = df.drop("disease", axis=1)
y = df["disease"]

model = RandomForestClassifier(random_state=42)
model.fit(X, y)

# === Step 3: Hospitals data with OP fees ===
hospital_data = {
    "Anantapur": {
        "Flu": [{"name": "KIMS Hospital, Anantapur", "fee": 400}, {"name": "Sree Lakshmi Hospital, Anantapur", "fee": 350}],
        "Heart Disease": [{"name": "Apollo Hospital, Anantapur", "fee": 700}, {"name": "Care Cardiac Centre, Anantapur", "fee": 650}],
        "Cold": [{"name": "Government General Hospital, Anantapur", "fee": 300}, {"name": "Medicare Clinic, Anantapur", "fee": 250}]
    },
    "Chittoor": {
        "Flu": [{"name": "Narayana Hospital, Chittoor", "fee": 400}, {"name": "SVIMS Fever Care, Tirupati", "fee": 450}],
        "Heart Disease": [{"name": "Sri Padmavathi Cardiac Centre, Tirupati", "fee": 750}, {"name": "Apollo Hospitals, Tirupati", "fee": 800}],
        "Cold": [{"name": "City Hospital, Chittoor", "fee": 250}, {"name": "Bharathi Clinic, Chittoor", "fee": 200}]
    },
    "Guntur": {
        "Flu": [{"name": "Guntur General Hospital, Guntur", "fee": 400}, {"name": "Ramesh Hospital, Guntur", "fee": 350}],
        "Heart Disease": [{"name": "Pulse Heart Centre, Guntur", "fee": 700}, {"name": "NRI Medical College Hospital, Mangalagiri", "fee": 750}],
        "Cold": [{"name": "Care Polyclinic, Guntur", "fee": 200}, {"name": "Sudha ENT Clinic, Guntur", "fee": 250}]
    },
    "Krishna": {
        "Flu": [{"name": "Andhra Hospitals, Vijayawada", "fee": 500}, {"name": "Government General Hospital, Vijayawada", "fee": 300}],
        "Heart Disease": [{"name": "Manipal Hospital, Vijayawada", "fee": 700}, {"name": "Pulse Heart Centre, Vijayawada", "fee": 650}],
        "Cold": [{"name": "ENT Clinic, Vijayawada", "fee": 250}, {"name": "Care Clinic, Vijayawada", "fee": 200}]
    },
    "East Godavari": {
        "Flu": [{"name": "Apollo Hospital, Kakinada", "fee": 600}, {"name": "Government General Hospital, Kakinada", "fee": 350}],
        "Heart Disease": [{"name": "Care Hospital, Rajahmundry", "fee": 550}, {"name": "Medicover Heart Institute, Rajahmundry", "fee": 750}],
        "Cold": [{"name": "City Clinic, Rajahmundry", "fee": 300}, {"name": "ENT Care, Rajahmundry", "fee": 250}]
    },
    "West Godavari": {
        "Flu": [{"name": "Aditya Hospital, Eluru", "fee": 400}, {"name": "Government Hospital, Eluru", "fee": 300}],
        "Heart Disease": [{"name": "Surya Heart & General Hospital, Bhimavaram", "fee": 650}, {"name": "Medicover Hospital, Eluru", "fee": 700}],
        "Cold": [{"name": "Care Polyclinic, Bhimavaram", "fee": 250}, {"name": "City Clinic, Eluru", "fee": 200}]
    },
    "Nellore": {
        "Flu": [{"name": "KIMS Hospital, Nellore", "fee": 500}, {"name": "Government Hospital, Nellore", "fee": 300}],
        "Heart Disease": [{"name": "Apollo Speciality Hospital, Nellore", "fee": 650}, {"name": "Medicover Hospital, Nellore", "fee": 700}],
        "Cold": [{"name": "Sanjeevani Clinic, Nellore", "fee": 200}, {"name": "City ENT Clinic, Nellore", "fee": 250}]
    },
    "Prakasam": {
        "Flu": [{"name": "RIMS Government Hospital, Ongole", "fee": 300}, {"name": "Apollo Clinic, Ongole", "fee": 500}],
        "Heart Disease": [{"name": "Sai Sudha Hospital, Ongole", "fee": 400}, {"name": "Medicover Hospital, Ongole", "fee": 650}],
        "Cold": [{"name": "City Clinic, Ongole", "fee": 200}, {"name": "ENT Care, Ongole", "fee": 250}]
    },
    "Kurnool": {
        "Flu": [{"name": "Government General Hospital, Kurnool", "fee": 300}, {"name": "KIMS Hospital, Kurnool", "fee": 500}],
        "Heart Disease": [{"name": "Viswabharathi Super Speciality Hospital, Kurnool", "fee": 600}, {"name": "Apollo Hospital, Kurnool", "fee": 750}],
        "Cold": [{"name": "City Clinic, Kurnool", "fee": 200}, {"name": "Health Plus Clinic, Kurnool", "fee": 250}]
    },
    "Kadapa": {
        "Flu": [{"name": "Government Medical College Hospital, Kadapa", "fee": 300}, {"name": "Sudha Heart & General Hospital, Kadapa", "fee": 500}],
        "Heart Disease": [{"name": "RIMS Hospital, Kadapa", "fee": 400}, {"name": "Medicover Heart Centre, Kadapa", "fee": 650}],
        "Cold": [{"name": "City Clinic, Kadapa", "fee": 200}, {"name": "Sai ENT Clinic, Kadapa", "fee": 250}]
    },
    "Visakhapatnam": {
        "Flu": [{"name": "KGH Hospital, Visakhapatnam", "fee": 300}, {"name": "Care Hospital, Visakhapatnam", "fee": 650}],
        "Heart Disease": [{"name": "Apollo Hospitals, Visakhapatnam", "fee": 700}, {"name": "Medicover Heart Institute, Visakhapatnam", "fee": 800}],
        "Cold": [{"name": "City Clinic, Visakhapatnam", "fee": 200}, {"name": "ENT Care, Visakhapatnam", "fee": 250}]
    },
    "Vizianagaram": {
        "Flu": [{"name": "Maharajah Institute Hospital, Vizianagaram", "fee": 400}, {"name": "Government District Hospital, Vizianagaram", "fee": 300}],
        "Heart Disease": [{"name": "Sunrise Heart Centre, Vizianagaram", "fee": 700}, {"name": "Care Cardiac Hospital, Vizianagaram", "fee": 750}],
        "Cold": [{"name": "City Clinic, Vizianagaram", "fee": 200}, {"name": "ENT Clinic, Vizianagaram", "fee": 250}]
    },
    "Srikakulam": {
        "Flu": [{"name": "RIMS Hospital, Srikakulam", "fee": 350}, {"name": "Life Line Hospital, Srikakulam", "fee": 400}],
        "Heart Disease": [{"name": "Government Heart Centre, Srikakulam", "fee": 700}, {"name": "Care Hospital, Srikakulam", "fee": 750}],
        "Cold": [{"name": "City Clinic, Srikakulam", "fee": 250}, {"name": "Wellness Clinic, Srikakulam", "fee": 300}]
    },
    "Nandyal": {
        "Flu": [{"name": "Government Hospital, Nandyal", "fee": 300}, {"name": "Sri Sai Multi Speciality Hospital, Nandyal", "fee": 450}],
        "Heart Disease": [{"name": "Medicover Hospital, Nandyal", "fee": 500}, {"name": "LifeLine Heart Centre, Nandyal", "fee": 650}],
        "Cold": [{"name": "City Clinic, Nandyal", "fee": 200}, {"name": "ENT Care, Nandyal", "fee": 250}]
    },
    "Tirupati": {
        "Flu": [{"name": "SVIMS, Tirupati", "fee": 400}, {"name": "Apollo Hospitals, Tirupati", "fee": 750}],
        "Heart Disease": [{"name": "Sri Padmavathi Hospital, Tirupati", "fee": 500}, {"name": "Medicover Heart Institute, Tirupati", "fee": 800}],
        "Cold": [{"name": "City Clinic, Tirupati", "fee": 250}, {"name": "Health Plus Clinic, Tirupati", "fee": 300}]
    },
    "Eluru": {
        "Flu": [{"name": "Government General Hospital, Eluru", "fee": 300}, {"name": "Adithya Multi Speciality Hospital, Eluru", "fee": 400}],
        "Heart Disease": [{"name": "Rao Hospital, Eluru", "fee": 350}, {"name": "Medicover Hospital, Eluru", "fee": 600}],
        "Cold": [{"name": "City Clinic, Eluru", "fee": 200}, {"name": "ENT Care, Eluru", "fee": 250}]
    },
    "Palnadu": {
        "Flu": [{"name": "Government Hospital, Narasaraopet", "fee": 300}, {"name": "Apollo Clinic, Narasaraopet", "fee": 450}],
        "Heart Disease": [{"name": "Care Heart Centre, Narasaraopet", "fee": 700}, {"name": "Medicover Heart Institute, Narasaraopet", "fee": 750}],
        "Cold": [{"name": "City Clinic, Narasaraopet", "fee": 200}, {"name": "ENT Care, Narasaraopet", "fee": 250}]
    },
    "Bapatla": {
        "Flu": [{"name": "Government Hospital, Bapatla", "fee": 300}, {"name": "Krishna Hospital, Bapatla", "fee": 400}],
        "Heart Disease": [{"name": "Apollo Hospital, Bapatla", "fee": 700}, {"name": "Care Cardiac Centre, Bapatla", "fee": 650}],
        "Cold": [{"name": "City Clinic, Bapatla", "fee": 200}, {"name": "ENT Care, Bapatla", "fee": 250}]
    },
    "Dr. B.R. Ambedkar Konaseema": {
        "Flu": [{"name": "Government Hospital, Amalapuram", "fee": 300}, {"name": "Apollo Clinic, Amalapuram", "fee": 450}],
        "Heart Disease": [{"name": "Medicover Heart Institute, Amalapuram", "fee": 750}, {"name": "Care Cardiac Centre, Amalapuram", "fee": 700}],
        "Cold": [{"name": "ENT Clinic, Amalapuram", "fee": 200}, {"name": "City Clinic, Amalapuram", "fee": 250}]
    },
    "Annamayya": {
        "Flu": [{"name": "Government Hospital, Rayachoti", "fee": 300}, {"name": "Apollo Clinic, Rayachoti", "fee": 450}],
        "Heart Disease": [{"name": "Medicover Heart Institute, Rayachoti", "fee": 700}, {"name": "Care Heart Centre, Rayachoti", "fee": 650}],
        "Cold": [{"name": "City Clinic, Rayachoti", "fee": 200}, {"name": "ENT Care, Rayachoti", "fee": 250}]
    },
    "Alluri Sitharama Raju": {
        "Flu": [{"name": "Government Hospital, Paderu", "fee": 300}, {"name": "LifeLine Hospital, Paderu", "fee": 400}],
        "Heart Disease": [{"name": "Care Heart Centre, Paderu", "fee": 700}, {"name": "Apollo Clinic, Paderu", "fee": 750}],
        "Cold": [{"name": "City Clinic, Paderu", "fee": 200}, {"name": "ENT Care, Paderu", "fee": 250}]
    },
    "Anakapalli": {
        "Flu": [{"name": "Government Hospital, Anakapalli", "fee": 300}, {"name": "Krishna Hospital, Anakapalli", "fee": 400}],
        "Heart Disease": [{"name": "Apollo Hospital, Anakapalli", "fee": 750}, {"name": "Care Cardiac Centre, Anakapalli", "fee": 700}],
        "Cold": [{"name": "ENT Clinic, Anakapalli", "fee": 200}, {"name": "City Clinic, Anakapalli", "fee": 250}]
    },
    "Others": {
        "Flu": [{"name": "CMC Vellore, Tamil Nadu", "fee": 500}, {"name": "JNMC Belagavi, Karnataka", "fee": 450}, {"name": "St. John's Rural Health Centre, Palakkad, Kerala", "fee": 400}],
        "Heart Disease": [{"name": "Sri Jayadeva Institute, Mysuru, Karnataka", "fee": 800}, {"name": "Amrita Institute, Kochi, Kerala", "fee": 750}, {"name": "Bharati Vidyapeeth Rural Hospital, Sangli, Maharashtra", "fee": 700}],
        "Cold": [{"name": "Tata Rural Health Centre, Jharkhand", "fee": 300}, {"name": "Banwasi Seva Ashram Clinic, Uttar Pradesh", "fee": 250}, {"name": "Holy Cross Hospital, Ambikapur, Chhattisgarh", "fee": 350}]
    }
}


# === Step 4: Home route ===
@app.route('/')
def home():
    return jsonify({"message": "✅ Smart Health Diagnosis Backend is running successfully!"})

# === Step 5: Prediction API ===
@app.route('/predict', methods=['POST'])
def predict():
    data = request.get_json()

    # Extract inputs safely
    try:
        input_data = [[
            data["age"], data["bp"], data["sugar"], data["cholesterol"],
            data["fever"], data["cough"], data["fatigue"],
            data["nausea"], data["headache"], data["breath"]
        ]]
    except KeyError as e:
        return jsonify({"error": f"Missing field: {str(e)}"}), 400

    # Predict disease using ML model
    prediction = model.predict(input_data)[0]
    district = data.get("district", "Others")

    # === Step 6: Classify condition & suggestion ===
    if prediction == "Heart Disease":
        condition = "Severe"
        suggestion = "⚠️ Visit a hospital immediately for cardiac evaluation."
    elif prediction == "Flu":
        condition = "Mild"
        suggestion = "💧 Take rest, stay hydrated, and monitor symptoms."
    else:
        condition = "Better"
        suggestion = "😊 You seem fine. Just take basic precautions."

    # === Step 7: Fetch nearby hospitals with fees ===
    hospitals = hospital_data.get(district, {}).get(prediction, [])
    if not hospitals:
        hospitals = hospital_data["Others"].get(prediction, [{"name": "Nearest Hospital", "fee": 300}])

    # === Step 8: Return JSON response ===
    return jsonify({
        "district": district,
        "disease": prediction,
        "condition": condition,
        "suggestion": suggestion,
        "nearby_hospitals": hospitals
    })

if __name__ == '__main__':
    app.run(debug=True)