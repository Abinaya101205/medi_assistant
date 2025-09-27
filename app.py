from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# Symptom to first aid mapping (Backend)
first_aid_data = {
    "fever": [
        "Take plenty of rest.",
        "Drink lots of fluids to stay hydrated.",
        "Use paracetamol or fever-reducing medication if necessary.",
        "Monitor temperature regularly.",
        "Seek medical attention if fever is very high or persistent."
    ],
    "headache": [
        "Rest in a quiet and dark room.",
        "Drink water to stay hydrated.",
        "Avoid screen time and bright lights.",
        "Use pain relief if needed.",
        "Seek medical help if severe or persistent."
    ],
    "cold": [
        "Drink warm fluids like tea or soup.",
        "Rest adequately.",
        "Use steam inhalation to clear nasal passages.",
        "Keep warm and avoid cold exposure.",
        "Take OTC cold medicine if required."
    ],
    "cough": [
        "Drink warm water or herbal tea.",
        "Use honey to soothe throat.",
        "Avoid cold drinks and ice.",
        "Use throat lozenges if needed.",
        "Consult a doctor if cough persists or worsens."
    ],
    "cut": [
        "Wash the wound with clean water.",
        "Apply antiseptic or disinfectant.",
        "Cover with a sterile bandage.",
        "Apply gentle pressure if bleeding continues.",
        "Seek medical care if bleeding is severe or deep."
    ],
    "burn": [
        "Run cool water over the burn for 10–20 minutes.",
        "Cover with a clean, non-stick cloth.",
        "Do not apply ointments immediately.",
        "Avoid breaking blisters.",
        "Seek medical help for severe burns."
    ],
    "choking": [
        "Perform the Heimlich maneuver immediately.",
        "Encourage the person to cough if possible.",
        "Call emergency services if blockage persists.",
        "Check if the airway is cleared.",
        "Do not give food or water until fully recovered."
    ],
    "fainting": [
        "Lay the person down on a flat surface.",
        "Elevate legs slightly to improve blood flow.",
        "Ensure fresh air and loosen tight clothing.",
        "Monitor breathing and pulse.",
        "Seek medical attention if unconsciousness continues."
    ],
    "nosebleed": [
        "Sit upright and lean slightly forward.",
        "Pinch the soft part of the nose for 10 minutes.",
        "Do not tilt the head backward.",
        "Apply a cold compress on the nose bridge.",
        "Seek medical help if bleeding continues."
    ],
    "sprain": [
        "Rest the injured area.",
        "Apply ice for 15–20 minutes.",
        "Compress with an elastic bandage.",
        "Elevate the limb above heart level.",
        "Seek medical attention if swelling or pain is severe."
    ],
    "allergy": [
        "Avoid the allergen immediately.",
        "Take antihistamine if mild.",
        "Use an epinephrine injector for severe reactions.",
        "Monitor breathing and swelling.",
        "Call emergency services if symptoms worsen."
    ],
    "diarrhea": [
        "Drink plenty of fluids to prevent dehydration.",
        "Use oral rehydration salts if needed.",
        "Avoid fatty and spicy foods temporarily.",
        "Rest and monitor symptoms.",
        "Seek medical help if diarrhea persists or blood is present."
    ],
    "vomiting": [
        "Drink small sips of water or oral rehydration solution.",
        "Rest in a comfortable position.",
        "Avoid solid food until symptoms improve.",
        "Monitor for signs of dehydration.",
        "Seek medical attention if vomiting persists or blood is present."
    ],
    "dehydration": [
        "Drink water or oral rehydration solution frequently.",
        "Avoid sugary or caffeinated drinks.",
        "Rest in a cool place.",
        "Monitor for dizziness, low blood pressure, or dry mouth.",
        "Seek medical care if severe symptoms appear."
    ],
    "burning sensation": [
        "Identify the cause of the burn.",
        "Flush the area with plenty of water if chemical.",
        "Avoid applying ointments unless recommended.",
        "Cover with a clean cloth if needed.",
        "Seek medical attention for severe pain or large areas affected."
    ],
    "fracture": [
        "Immobilize the affected limb.",
        "Apply a splint if available.",
        "Avoid moving the injured area unnecessarily.",
        "Apply ice to reduce swelling.",
        "Call emergency services for proper care."
    ],
    "back pain": [
        "Rest and avoid heavy lifting.",
        "Apply hot/cold compress as needed.",
        "Stretch gently if possible.",
        "Maintain good posture.",
        "Seek medical advice if pain is severe or persistent."
    ],
    "sore throat": [
        "Gargle warm salt water.",
        "Drink warm fluids.",
        "Avoid irritants like smoke.",
        "Use throat lozenges if needed.",
        "See a doctor if pain persists."
    ],
    "dizziness": [
        "Sit or lie down immediately.",
        "Drink water to stay hydrated.",
        "Avoid sudden movements.",
        "Eat something if low blood sugar suspected.",
        "Seek medical care if frequent or severe."
    ],
    "chest pain": [
        "Sit down and rest.",
        "Call emergency services immediately.",
        "Avoid physical exertion.",
        "Chew aspirin if recommended.",
        "Do not ignore symptoms, seek urgent care."
    ],
    "insomnia": [
        "Maintain a regular sleep schedule.",
        "Avoid caffeine or heavy meals before bed.",
        "Keep your bedroom dark and quiet.",
        "Try relaxation techniques or meditation.",
        "Consult a doctor if insomnia persists."
    ],
    "anxiety": [
        "Practice deep breathing exercises.",
        "Engage in light physical activity.",
        "Avoid caffeine and alcohol.",
        "Talk to a friend or counselor.",
        "Seek professional help if severe or persistent."
    ],
    "constipation": [
        "Drink plenty of water.",
        "Eat high-fiber foods like fruits and vegetables.",
        "Exercise regularly to stimulate bowel movement.",
        "Avoid delaying the urge to go.",
        "Use mild laxatives only if recommended by a doctor."
    ],
    "muscle cramps": [
        "Stretch and gently massage the affected muscle.",
        "Drink water or electrolyte solution.",
        "Apply heat or cold pack if needed.",
        "Avoid overexertion during exercise.",
        "Consult a doctor if cramps are frequent or severe."
    ],
    "blurred vision": [
        "Rest your eyes and avoid screen strain.",
        "Ensure adequate lighting when reading.",
        "Hydrate properly.",
        "Avoid driving or operating machinery.",
        "See an eye specialist if symptoms persist."
    ],
    "earache": [
        "Apply a warm compress to the affected ear.",
        "Avoid inserting objects into the ear.",
        "Take pain relief if necessary.",
        "Keep the ear dry if infection suspected.",
        "Consult a doctor if pain or discharge continues."
    ],
    "nausea": [
        "Sit or lie down in a comfortable position.",
        "Drink small sips of water or ginger tea.",
        "Avoid strong odors or heavy meals.",
        "Eat bland foods if hungry.",
        "Seek medical attention if vomiting persists."
    ],
    "high blood pressure": [
        "Rest and reduce stress.",
        "Avoid salty foods and alcohol.",
        "Monitor blood pressure regularly.",
        "Exercise moderately if allowed by doctor.",
        "Consult a healthcare provider for management."
    ],
    "low blood sugar": [
        "Eat or drink something with sugar immediately.",
        "Sit down and rest.",
        "Monitor blood sugar if diabetic.",
        "Avoid driving or dangerous activities until stable.",
        "Seek medical care if symptoms persist or worsen."
    ],
    "ear ringing": [
        "Avoid loud noises and give ears rest.",
        "Reduce stress and caffeine intake.",
        "Check for earwax blockage.",
        "Stay hydrated.",
        "Consult a doctor if ringing persists."
    ]
}


@app.route('/')
def home():
    return render_template('index.html')

# API endpoint to get first aid instructions
@app.route('/get_first_aid', methods=['POST'])
def get_first_aid():
    data = request.json
    user_symptoms = data.get("symptoms", [])
    recognized = {}
    unrecognized = []

    for symptom in user_symptoms:
        key = symptom.lower().strip()
        if key in first_aid_data:
            recognized[key] = first_aid_data[key]
        else:
            unrecognized.append(symptom)

    return jsonify({"recognized": recognized, "unrecognized": unrecognized})

if __name__ == '__main__':
    app.run(debug=True)
