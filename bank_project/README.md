# BankSight AI — Term Deposit Predictor

A world-class premium web app built with Flask that predicts bank term deposit subscriptions using a **Random Forest Classifier**.

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
python app.py
```

### 3. Open in browser
```
http://localhost:5000
```

---

## 📁 Project Structure

```
bank_project/
├── app.py                  # Flask backend + prediction API
├── model.pkl               # Trained Random Forest model
├── requirements.txt
├── templates/
│   └── index.html          # Main page (single-page app)
└── static/
    ├── css/
    │   └── style.css       # Premium light theme styles
    └── js/
        └── main.js         # Prediction UI + animations
```

---

## 🧠 Model Details

| Property        | Value                         |
|-----------------|-------------------------------|
| Algorithm       | Random Forest Classifier      |
| Dataset         | UCI Bank Marketing Dataset    |
| Features        | 16                            |
| Target          | Term deposit subscription     |
| Classes         | Yes / No                      |

### Input Features

| Feature    | Type        | Description                                    |
|------------|-------------|------------------------------------------------|
| age        | numeric     | Client age                                     |
| job        | categorical | Type of job                                    |
| marital    | categorical | Marital status                                 |
| education  | categorical | Education level                                |
| default    | binary      | Has credit in default?                         |
| balance    | numeric     | Average yearly balance (€)                     |
| housing    | binary      | Has housing loan?                              |
| loan       | binary      | Has personal loan?                             |
| contact    | categorical | Contact communication type                     |
| day        | numeric     | Last contact day of month                      |
| month      | categorical | Last contact month                             |
| duration   | numeric     | Last contact duration in seconds               |
| campaign   | numeric     | Number of contacts this campaign               |
| pdays      | numeric     | Days since last contacted (−1 = never)        |
| previous   | numeric     | Number of contacts before this campaign        |
| poutcome   | categorical | Outcome of previous marketing campaign         |

---

## 🌐 API Endpoints

### `GET /`
Returns the main web interface.

### `POST /predict`
Accepts JSON body with all 16 features, returns prediction.

**Request:**
```json
{
  "age": "41",
  "job": "management",
  "marital": "married",
  "education": "secondary",
  "default": "no",
  "balance": "1500",
  "housing": "yes",
  "loan": "no",
  "contact": "cellular",
  "day": "15",
  "month": "may",
  "duration": "260",
  "campaign": "2",
  "pdays": "-1",
  "previous": "0",
  "poutcome": "unknown"
}
```

**Response:**
```json
{
  "prediction": 1,
  "label": "Yes – Will Subscribe",
  "confidence": 87.4,
  "yes_probability": 87.4,
  "no_probability": 12.6
}
```

### `GET /model-info`
Returns model metadata as JSON.

---

## 🎨 Design

- **Theme:** Premium editorial light theme
- **Fonts:** Cormorant Garamond (display) + DM Sans (body) + DM Mono (code)
- **Color Palette:** Warm creams, sandy browns, terracotta accent
- **Responsive:** Mobile-first, works on all screen sizes
- **Animations:** Smooth CSS transitions, floating feature tags, animated probability bars

---

Built with ❤️ using Flask · scikit-learn · Vanilla JS
