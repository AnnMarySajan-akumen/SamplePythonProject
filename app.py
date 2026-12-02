from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello! Welcome to DevOps Training."

@app.route("/how-are-you")
def hello():
    return "Learning Python and Docker is fun!"

@app.route("/about")
def about():
    return "This is my first Dockerized Flask application."

@app.route("/health")
def health():
    return jsonify(status="Application is running successfully!")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
