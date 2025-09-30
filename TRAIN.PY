import pandas as pd
import random
import string
import math
from collections import Counter
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import joblib


def generate_weak():
    length = random.randint(4, 7)
    if random.random() > 0.5:
        return ''.join(random.choice(string.ascii_lowercase) for _ in range(length))
    else:
        return ''.join(random.choice(string.digits) for _ in range(length))

def generate_medium():
    length = random.randint(8, 11)
    types = random.choice(['lu', 'ld', 'ud'])
    chars = ''
    if 'l' in types: chars += string.ascii_lowercase
    if 'u' in types: chars += string.ascii_uppercase
    if 'd' in types: chars += string.digits
    return ''.join(random.choice(chars) for _ in range(length))

def generate_strong():
    length = random.randint(12, 16)
    chars = string.ascii_letters + string.digits + string.punctuation
    return ''.join(random.choice(chars) for _ in range(length))

passwords = []
strengths = []
for _ in range(1000):
    passwords.append(generate_weak())
    strengths.append(0)  # Weak
for _ in range(1000):
    passwords.append(generate_medium())
    strengths.append(1)  # Medium
for _ in range(1000):
    passwords.append(generate_strong())
    strengths.append(2)  # Strong

df = pd.DataFrame({'password': passwords, 'strength': strengths})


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

# Prepare data
X = pd.DataFrame(df['password'].apply(extract_features).tolist())
y = df['strength']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

models = {
    'LogisticRegression': LogisticRegression(max_iter=1000),
    'RandomForest': RandomForestClassifier(n_estimators=100),
    'MLP': MLPClassifier(hidden_layer_sizes=(100,), max_iter=1000)
}

results = {}
for name, model in models.items():
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    results[name] = {
        'accuracy': accuracy_score(y_test, y_pred),
        'precision': precision_score(y_test, y_pred, average='weighted'),
        'recall': recall_score(y_test, y_pred, average='weighted'),
        'f1': f1_score(y_test, y_pred, average='weighted')
    }

print("Model Evaluation Results:")
for name, metrics in results.items():
    print(f"{name}: Accuracy={metrics['accuracy']:.4f}, Precision={metrics['precision']:.4f}, Recall={metrics['recall']:.4f}, F1={metrics['f1']:.4f}")


best_model = RandomForestClassifier(n_estimators=100)
best_model.fit(X, y)


joblib.dump(best_model, 'model.pkl')
print("Best model saved as model.pkl")