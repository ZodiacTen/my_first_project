import os
from flask import Flask, jsonify

app = Flask(__name__)


@app.route('/health')
def health():
    return jsonify({'status': 'running', 'message': 'API is healthy'})


@app.route('/hello/<name>')
def hello(name):
    return jsonify({'greeting': f'Hello, {name}!'})


if __name__ == '__main__':
    # PORT env var lets us avoid 5000 (macOS AirPlay uses it); default per the sheet
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
