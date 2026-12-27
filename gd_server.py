import os
import random, string
from flask import Flask, request, jsonify

app = Flask(__name__)
levels = {}

def gen_code():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))

@app.route('/levels', methods=['POST'])
def publish():
    data = request.get_data(as_text=True)
    code = gen_code()
    levels[code] = data
    return jsonify({"code": code})

@app.route('/levels/<code>', methods=['GET'])
def get_level(code):
    if code in levels:
        return levels[code], 200, {'Content-Type': 'text/plain'}
    return "Not found", 404

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 8080)))
