<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Bankruptcy Prediction</title>
    <style>
        body { font-family: Arial, sans-serif; background-color: #f0f2f5; padding: 20px; }
        .container { max-width: 700px; margin: auto; background: white; padding: 20px; border-radius: 10px; box-shadow: 0 0 10px rgba(0,0,0,0.1); }
        h1 { text-align: center; }
        form { display: flex; flex-direction: column; }
        label { margin-top: 10px; font-weight: bold; }
        input[type=text] { padding: 8px; margin-top: 5px; border-radius: 5px; border: 1px solid #ccc; }
        input[type=submit] { margin-top: 20px; padding: 10px; background-color: #4CAF50; color: white; border: none; border-radius: 5px; cursor: pointer; }
        input[type=submit]:hover { background-color: #45a049; }
        .result { margin-top: 20px; font-size: 1.2em; font-weight: bold; }
    </style>
</head>
<body>
    <div class="container">
        <h1>Bankruptcy Prediction System</h1>
        <form method="POST">
            {% for feature in features %}
                <label for="{{ feature }}">{{ feature }}:</label>
                <input type="text" name="{{ feature }}" required>
            {% endfor %}
            <input type="submit" value="Predict">
        </form>

        {% if prediction is not none %}
            <div class="result">
                Prediction: {% if prediction == 1 %} Bankrupt {% else %} Not Bankrupt {% endif %}
            </div>
        {% endif %}
    </div>
</body>
</html>
