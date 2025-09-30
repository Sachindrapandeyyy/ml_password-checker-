
# 🔐 Password Strength Predictor (ML + Flask)

A Machine Learning powered web app to evaluate password strength.
Includes both **rule-based real-time checks** (JavaScript) and **ML-based prediction** (Flask + scikit-learn).

---

## 📌 How to Run

### Step 1: Train the Model

Run the training script to generate/train models and save the best one (`model.pkl`):

```bash
python TRAIN.PY
```

* Uses a **synthetic dataset** for demo purposes.
* Replace with real data (e.g., Kaggle’s *Password Strength Classifier Dataset*) for better accuracy.
* **Output:** Model evaluation metrics and saved model file (`model.pkl`).

---

### Step 2: Start the Flask App

Run the development server:

```bash
python APP.PY
```

* Access the app at: [http://127.0.0.1:5000/](http://127.0.0.1:5000/)
* Enter a password and submit to see **ML-based strength feedback**.
* Test edge cases (empty input, very long passwords, etc.).

---

### Step 3: Create & Activate Virtual Environment (if not already done)

#### On Unix/Mac:

```bash
python -m venv venv
source venv/bin/activate
```

#### On Windows:

```bash
python -m venv venv
venv\Scripts\activate
```

---

## 📂 Project Structure

```
DIVYANSHU_PROJECT/
├── TEMPLATES/
│   └── index.html       # Enhanced HTML template with Bootstrap + JS
├── venv/                # Virtual environment (not in Git)
├── APP.PY               # Main Flask application
├── TRAIN.PY             # Script to train and save the ML model
├── model.pkl            # Saved ML model (generated after training)
├── requirements.txt     # Python dependencies
└── README.md            # This file
```

---

## ⚙️ Prerequisites

* Python **3.8+**
* Git *(optional, for version control)*

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🚀 Production Deployment

For enterprise-level deployment:

1. Install Gunicorn

   * Add `gunicorn` to `requirements.txt`
   * Install:

     ```bash
     pip install -r requirements.txt
     ```

2. Run with Gunicorn:

   ```bash
   gunicorn -w 4 -b 0.0.0.0:8000 APP:app
   ```

3. Deploy to a cloud platform:

   * **Render**: Create a Web Service → Select Python → Set start command to `gunicorn APP:app`.
   * **Heroku / AWS / GCP**: Similar setup.

4. (Optional) Add **Nginx** for reverse proxy + HTTPS in production.

---

## 💡 Usage Tips

* **Real Dataset:**
  Edit `TRAIN.PY` to load a CSV dataset (e.g., Kaggle).
  Example:

  ```python
  df = pd.read_csv("data.csv")
  ```

* **Customization:**

  * `index.html` → UI changes (Bootstrap, JS).
  * `APP.PY` → Backend features (API endpoints, custom feedback).

---

## 🛠️ Troubleshooting

* **Missing `model.pkl`** → Re-run `TRAIN.PY`.
* **Import errors** → Ensure venv is activated & dependencies installed.
* **UI issues** → Open browser console (`F12`) and check for JavaScript errors.

---



MIT License (feel free to modify & use).

---

