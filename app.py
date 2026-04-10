from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# Central registry for camera data
camera_registry = {}

@app.route('/update', methods=['POST'])
def update_data():
    global camera_registry
    data = request.get_json()
    if data and 'camera_id' in data:
        camera_registry[data['camera_id']] = data
    return {"status": "success"}

@app.route('/stream_data')
def get_data():
    return jsonify(list(camera_registry.values()))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
