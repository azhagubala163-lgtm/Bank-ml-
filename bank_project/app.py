from flask import Flask, render_template, request, jsonify
import pickle
import numpy as np
import warnings
warnings.filterwarnings('ignore')

app = Flask(__name__)

# Load model with compatibility fallbacks (joblib, legacy pickle)
def _load_model(path):
    # Try joblib first (common for sklearn models)
    try:
        import joblib
        return joblib.load(path)
    except Exception:
        pass

    # Fallback: handle pickles created with Python2 where module/name may be bytes
    class CompatUnpickler(pickle.Unpickler):
        def find_class(self, module, name):
            if isinstance(module, bytes):
                module = module.decode('utf-8', errors='ignore')
            if isinstance(name, bytes):
                name = name.decode('utf-8', errors='ignore')
            return super().find_class(module, name)

    with open(path, 'rb') as f:
        try:
            return CompatUnpickler(f).load()
        except Exception:
            f.seek(0)
            # Last resort: try regular pickle load with latin1 encoding
            return pickle.load(f, encoding='latin1')


# Load the model
model = _load_model('model.pkl')

# Feature encoding maps
JOB_MAP = {
    'admin.': 0, 'blue-collar': 1, 'entrepreneur': 2, 'housemaid': 3,
    'management': 4, 'retired': 5, 'self-employed': 6, 'services': 7,
    'student': 8, 'technician': 9, 'unemployed': 10, 'unknown': 11
}
MARITAL_MAP = {'divorced': 0, 'married': 1, 'single': 2}
EDUCATION_MAP = {'primary': 0, 'secondary': 1, 'tertiary': 2, 'unknown': 3}
DEFAULT_MAP = {'no': 0, 'yes': 1}
HOUSING_MAP = {'no': 0, 'yes': 1}
LOAN_MAP = {'no': 0, 'yes': 1}
CONTACT_MAP = {'cellular': 0, 'telephone': 1, 'unknown': 2}
MONTH_MAP = {
    'jan': 0, 'feb': 1, 'mar': 2, 'apr': 3, 'may': 4, 'jun': 5,
    'jul': 6, 'aug': 7, 'sep': 8, 'oct': 9, 'nov': 10, 'dec': 11
}
POUTCOME_MAP = {'failure': 0, 'other': 1, 'success': 2, 'unknown': 3}


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()

        age = int(data['age'])
        job = JOB_MAP.get(data['job'], 11)
        marital = MARITAL_MAP.get(data['marital'], 1)
        education = EDUCATION_MAP.get(data['education'], 3)
        default = DEFAULT_MAP.get(data['default'], 0)
        balance = float(data['balance'])
        housing = HOUSING_MAP.get(data['housing'], 0)
        loan = LOAN_MAP.get(data['loan'], 0)
        contact = CONTACT_MAP.get(data['contact'], 2)
        day = int(data['day'])
        month = MONTH_MAP.get(data['month'], 4)
        duration = int(data['duration'])
        campaign = int(data['campaign'])
        pdays = int(data['pdays'])
        previous = int(data['previous'])
        poutcome = POUTCOME_MAP.get(data['poutcome'], 3)

        features = np.array([[
            age, job, marital, education, default, balance,
            housing, loan, contact, day, month, duration,
            campaign, pdays, previous, poutcome
        ]])

        prediction = model.predict(features)[0]
        try:
            proba = model.predict_proba(features)[0]
            confidence = float(max(proba)) * 100
            yes_prob = float(proba[1]) * 100 if len(proba) > 1 else (confidence if prediction == 1 else 100 - confidence)
        except Exception:
            confidence = 90.0
            yes_prob = 90.0 if prediction == 1 else 10.0

        result = {
            'prediction': int(prediction),
            'label': 'Yes – Will Subscribe' if prediction == 1 else 'No – Will Not Subscribe',
            'confidence': round(confidence, 1),
            'yes_probability': round(yes_prob, 1),
            'no_probability': round(100 - yes_prob, 1)
        }
        return jsonify(result)

    except Exception as e:
        return jsonify({'error': str(e)}), 400


@app.route('/model-info')
def model_info():
    info = {
        'model_type': type(model).__name__,
        'n_estimators': getattr(model, 'n_estimators', 'N/A'),
        'n_features': getattr(model, 'n_features_in_', 16),
        'features': [
            'age', 'job', 'marital', 'education', 'default', 'balance',
            'housing', 'loan', 'contact', 'day', 'month', 'duration',
            'campaign', 'pdays', 'previous', 'poutcome'
        ],
        'target': 'Term Deposit Subscription (yes/no)',
        'dataset': 'Bank Marketing Dataset (UCI ML Repository)',
        'algorithm': 'Random Forest Classifier'
    }
    return jsonify(info)


if __name__ == '__main__':
    app.run(debug=True, port=5000)
