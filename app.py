from flask import Flask, request, render_template_string
import numpy as np
from sklearn.linear_model import LinearRegression

app = Flask(__name__)

# =========================
# Step 1: Train Model
# =========================
X = np.array([
    [100], [102], [101], [105], [107], [110], [108]
])

y = np.array([
    102, 101, 105, 107, 110, 108, 111
])

model = LinearRegression()
model.fit(X, y)

# =========================
# Step 2: HTML Template
# =========================
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Stock Predictor</title>
    <style>
        body {
            font-family: Arial;
            text-align: center;
            margin-top: 100px;
            background-color: #f4f4f4;
        }
        input, button {
            padding: 10px;
            font-size: 16px;
            margin: 5px;
        }
        .box {
            background: white;
            padding: 30px;
            display: inline-block;
            border-radius: 10px;
            box-shadow: 0px 0px 10px gray;
        }
        .result {
            margin-top: 20px;
            font-size: 22px;
            color: green;
        }
    </style>
</head>
<body>

<div class="box">
    <h1>📈 Stock Price Predictor</h1>

    <form method="POST">
        <input type="number" step="0.01" name="price" placeholder="Enter today's price" required>
        <br>
        <button type="submit">Predict</button>
    </form>

    {% if prediction is not none %}
        <div class="result">
            Predicted Next Price: {{ prediction }}
        </div>
    {% endif %}
</div>

</body>
</html>
"""

# =========================
# Step 3: Route
# =========================
@app.route("/", methods=["GET", "POST"])
def home():
    prediction = None

    if request.method == "POST":
        price = request.form.get("price")

        if price:
            price = float(price)
            input_data = np.array([[price]])
            prediction = round(float(model.predict(input_data)[0]), 2)

    return render_template_string(HTML, prediction=prediction)

# =========================
# Step 4: Run App
# =========================
if __name__ == "__main__":
    app.run(debug=True)