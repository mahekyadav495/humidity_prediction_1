from flask import Flask, request, jsonify
import pickle
app = Flask(__name__)
model = pickle.load(open("model.pkl","rb"))
@app.route('/')
def home():
    return "API  is running"

@app.route('/predict',methods=['post'])
def predict():
    data=request.json
    exp=data["temperature"]
    result=model.predict([[exp]])
    return jsonify({
        "humidity": int(result[0])
    })
if __name__ == '__main__':
    app.run(debug=True)    