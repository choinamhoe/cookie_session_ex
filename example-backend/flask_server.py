from flask import Flask, request, jsonify  

app = Flask(__name__)

@app.route('/')
def home():
    return "Hello, Flask!", 200

@app.route('/api/data')
def get_data():
    data = {"message": "Hello, Flask!", "status": "success"}
    return jsonify(data), 200

@app.route('/hello/<name>')
def hello(name):
    return f"Hello, {name}!", 200

@app.route('/api/post', methods=['POST'])
def handle_post():
    data = request.get_json()  # JSON 데이터 받기
    return jsonify({"received": data}), 201


if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0", port=8080)