from flask import Flask, request, render_template
import pandas as pd
import pickle
from sklearn.preprocessing import StandardScaler

app = Flask(__name__)

# Load the model directly (assuming 'best_model.pkl' exists)
try:
    with open('best_model.pkl', 'rb') as f:
        model = pickle.load(f)
except FileNotFoundError:
    print("Error: 'best_model.pkl' not found. Run ml.py or ml2.py first to generate it.")
    exit(1)


@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    error_msg = None  # Μεταβλητή για αποθήκευση μηνύματος λάθους

    # Παίρνουμε τα ονόματα των χαρακτηριστικών από τον scaler του μοντέλου
    # για να φτιάξουμε τη φόρμα δυναμικά
    try:
        features = model.named_steps['scaler'].feature_names_in_
    except AttributeError:
        # Fallback αν το μοντέλο δεν έχει scaler pipeline (π.χ. είναι σκέτο μοντέλο)
        # Προσοχή: Εδώ υποθέτουμε ότι το pkl είναι Pipeline όπως στο ml2.py
        features = []
        error_msg = "Model structure error: Could not verify features."

    if request.method == 'POST':
        try:
            # Backend Validation: Προσπαθούμε να μετατρέψουμε τα δεδομένα σε float
            input_data = []
            for col in features:
                value = request.form.get(col)
                if not value:
                    raise ValueError(f"Missing value for {col}")
                input_data.append(float(value))

            # Δημιουργία DataFrame και Πρόβλεψη
            input_df = pd.DataFrame([input_data], columns=features)
            prediction = model.predict(input_df)[0]

        except ValueError:
            # Αν ο χρήστης έβαλε γράμματα ή άφησε κενά
            error_msg = "Σφάλμα Εισαγωγής: Παρακαλώ εισάγετε έγκυρους αριθμούς σε όλα τα πεδία."
        except Exception as e:
            # Γενικό σφάλμα για να μην κρασάρει ο server
            error_msg = f"Παρουσιάστηκε σφάλμα συστήματος: {str(e)}"

    return render_template('index.html', prediction=prediction, error=error_msg, features=features)


if __name__ == '__main__':
    app.run(debug=True)