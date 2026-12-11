import pickle
import flask
from flask import Flask,render_template,request
import numpy as np
#Load the file
with open("ML.pkl","rb") as f:
    model=pickle.load(f)
app = Flask(__name__)
@app.route("/")
def fun():
    return render_template("index.html")
@app.route("/predict",methods=["POST"])
def prediction():
    #Creating_inputs
    fixed_acidity = float(request.form["Fixed Acidity"])
    volatile_acidity = float(request.form["Volatile Acidity"])
    citric_acid = float(request.form["Citric Acid"])
    residual_sugar = float(request.form["Residual Sugar"])
    chlorides = float(request.form["Chlorides"])
    free_sulfur_dioxide = float(request.form["Free Sulfur Dioxide"])
    total_sulfur_dioxide = float(request.form["Total Sulfur Dioxide"])
    density = float(request.form["Density"])
    ph = float(request.form["pH"])
    sulphates = float(request.form["Sulphates"])
    alcohol = float(request.form["Alcohol"])
    features = np.array([[fixed_acidity,volatile_acidity,citric_acid,residual_sugar,chlorides,free_sulfur_dioxide,total_sulfur_dioxide,density,ph,sulphates,alcohol]])
    result = model.predict(features)[0]
    print(f"Predicted Wine Quality: {result}")
    final_result = str(result)
    return render_template("index.html", prediction_text=final_result)
if __name__ == "__main__":
    app.run(debug=True)