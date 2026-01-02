from flask import Flask, render_template, request
import joblib
import numpy as np

app = Flask(__name__)

# Load the trained model
model = joblib.load('model/linear_model.pkl')

@app.route('/', methods=['GET', 'POST'])
def index():
    prediction = None
    if request.method == 'POST':
        steps = float(request.form['steps'])
        prediction = model.predict(np.array([[steps]]))[0]
        prediction = round(prediction, 2)
    return render_template('index.html', prediction=prediction)

if __name__ == "__main__":
    app.run(debug=True)
