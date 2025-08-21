from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return ("Hello Internship recuiters.\nThis is oluwaseyi playing with Flask framework,\nencapsulating it in a Docker container on a venv.")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
