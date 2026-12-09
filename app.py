from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    """Return a welcome message for the DevOps Flask app."""
    return "Hello, DevOps! Welcome to my simple Python Flask application."


@app.route("/about")
def about():
    """Return a short description of the application."""
    return "This is a simple Flask app created for a DevOps assignment."


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
