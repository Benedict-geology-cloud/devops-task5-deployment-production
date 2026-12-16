from flask import Flask, jsonify, request
import os
app = Flask(__name__)
@app.route('/')
def home():
    return jsonify({"project": "DevOps Task 5 - Production", "status": "running", "env": os.getenv("ENV", "production")})
@app.route('/health')
def health():
    return jsonify({"status": "healthy"}), 200
@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify([{"id": 1, "title": "Deploy to production", "status": "done"}])
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
