from flask import Flask, render_template, request
import pickle

app = Flask(__name__)


def calculate_bmi(height, weight):
    bmi = float(weight) / (float(height)/100) ** 2
    gaps = [-float('inf'), 18.5, 24.9, 29.9, 34.9, 39.9, float('inf')]
    categories = ['Underweight', 'Normal', 'Overweight', 'Obesity I', 'Obesity II', 'Obesity III']
    
    if bmi < 18.5:
        return [1, 0, 0, 0, 0,]
    if bmi > 18.5 and bmi <= 24.9:
        return [0, 1, 0, 0, 0]
    if bmi > 24.9 and bmi <= 29.9:
        return [0, 0, 1, 0, 0]
    if bmi > 29.9 and bmi <= 34.9:
        return [0, 0, 0, 1, 0]
    if bmi > 34.9 and bmi <= 39.9:
        return [0, 0, 0, 0, 1]
    if bmi > 39.9:
        return [0, 0, 0, 0, 0]




@app.route('/', methods=['POST','GET'])
def index():
    if request.method == 'POST':
        data = dict(request.form)
        print(data)
        print(list(data.values()))
        data = list(data.values())
        bmi = calculate_bmi(data[2], data[1])
        data.extend(bmi)
        fp = open(r"C:\Users\ahmad\OneDrive\Desktop\INjury\model\models.pkl","rb")
        model = pickle.load(fp)
        predict = model.predict([list(data)])
        print(predict)
        return render_template('prediction.html',pre=predict)
    return render_template('index.html',predict=None)

if __name__ == '__main__':
    app.run(debug=True)