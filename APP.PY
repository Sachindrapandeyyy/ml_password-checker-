from flask import Flask, render_template, request
import joblib
import math
from collections import Counter
import pandas as pd

app = Flask(__name__)

# Load the trained model
model = joblib.load('model.pkl')

# Feature extraction (same as in train.py)
def extract_features(password):
    features = {}
    features['length'] = len(password)
    features['num_upper'] = sum(1 for c in password if c.isupper())
    features['num_lower'] = sum(1 for c in password if c.islower())
    features['num_digit'] = sum(1 for c in password if c.isdigit())
    features['num_special'] = sum(1 for c in password if not c.isalnum())
    # Shannon entropy
    counts = Counter(password)
    total = len(password)
    entropy = 0
    if total > 0:
        for count in counts.values():
            p = count / total
            entropy -= p * math.log2(p)
    features['entropy'] = entropy
    return features

# Strength mapping
strength_map = {0: 'Weak', 1: 'Medium', 2: 'Strong'}
color_map = {0: 'danger', 1: 'warning', 2: 'success'}

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        password = request.form.get('password', '').strip()
        
        # Edge cases
        if not password:
            return render_template('index.html', error='Please enter a password.')
        if len(password) > 100:  # Arbitrary limit to prevent abuse
            return render_template('index.html', error='Password too long (max 100 characters).')
        
        # Extract features and predict
        try:
            features = extract_features(password)
            input_df = pd.DataFrame([features])
            prediction = model.predict(input_df)[0]
            strength = strength_map.get(prediction, 'Unknown')
            color = color_map.get(prediction, 'secondary')
            
            # Feedback explanation
            feedback = f"Strength: {strength}. "
            if prediction == 0:
                feedback += "Improve by adding length, variety (upper/lowercase, digits, symbols), and uniqueness."
            elif prediction == 1:
                feedback += "Good, but add more symbols or length for better security."
            else:
                feedback += "Excellent! High entropy and variety make it resistant to attacks."
            
            return render_template('index.html', strength=strength, color=color, feedback=feedback)
        except Exception as e:
            return render_template('index.html', error=f'An error occurred: {str(e)}')
    
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)  # For dev; use gunicorn for production