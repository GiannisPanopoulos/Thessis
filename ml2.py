import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, confusion_matrix
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
import matplotlib.pyplot as plt
import numpy as np

# Load the dataset
def load_data(file_path):
    df = pd.read_csv(file_path)
    X = df.drop('Bankrupt?', axis=1)
    y = df['Bankrupt?']
    return train_test_split(X, y, test_size=0.2, random_state=42)

# Define ML models to test
def get_models():
    return {
        'Logistic Regression': LogisticRegression(max_iter=1000),
        'Random Forest': RandomForestClassifier(n_estimators=100),
        'Support Vector Machine': SVC(),
        'K-Nearest Neighbors': KNeighborsClassifier(),
        'Decision Tree': DecisionTreeClassifier()
    }

# Evaluate models and create confusion matrices
def evaluate_models(X_train, X_test, y_train, y_test):
    models = get_models()
    results = {}

    for name, model in models.items():
        pipe = Pipeline([
            ('scaler', StandardScaler()),
            ('classifier', model)
        ])

        pipe.fit(X_train, y_train)
        y_pred = pipe.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        results[name] = accuracy

        print(f"{name}: Accuracy = {accuracy:.4f}")

        # Create confusion matrix
        cm = confusion_matrix(y_test, y_pred)

        # Plot confusion matrix manually with matplotlib
        plt.figure(figsize=(6, 5))
        plt.imshow(cm, interpolation='nearest', cmap='Blues')
        plt.title(f'Confusion Matrix - {name}')
        plt.colorbar()

        classes = ['Not Bankrupt', 'Bankrupt']
        tick_marks = np.arange(len(classes))
        plt.xticks(tick_marks, classes, rotation=45)
        plt.yticks(tick_marks, classes)

        # Write numbers on cells
        thresh = cm.max() / 2
        for i in range(cm.shape[0]):
            for j in range(cm.shape[1]):
                plt.text(j, i, format(cm[i, j], 'd'),
                         ha="center", va="center",
                         color="white" if cm[i, j] > thresh else "black")

        plt.ylabel('Actual')
        plt.xlabel('Predicted')
        plt.tight_layout()

        # Save each confusion matrix
        file_name = f"confusion_{name.replace(' ', '_')}.png"
        plt.savefig(file_name)
        plt.close()

        print(f"Saved confusion matrix: {file_name}")

    return results

if __name__ == "__main__":
    X_train, X_test, y_train, y_test = load_data('balanced_data.csv')
    results = evaluate_models(X_train, X_test, y_train, y_test)

    # Plot accuracies
    plt.figure(figsize=(10,6))
    plt.bar(results.keys(), results.values(), color='skyblue')
    plt.title('Model Accuracies')
    plt.ylabel('Accuracy')
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig('model_accuracies.png')
    plt.show()

    print("\nAccuracy plot saved as model_accuracies.png")

