from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def welcome():
    return jsonify(message="Welcome to the DevOps Git Workflow project!")


@app.get("/health")
def health():
    return jsonify(status="ok")
