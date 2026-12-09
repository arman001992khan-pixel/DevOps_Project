from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    """Return a welcome message for the DevOps Flask app."""
    return "Hello, DevOps! Welcome to my simple Python Flask application."


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
