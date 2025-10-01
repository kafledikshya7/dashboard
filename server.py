from flask import Flask
from capstone import capstone_bp

app = Flask(__name__)

#test
@app.route("/home")
def home():
    return "Backend is running!"

app.register_blueprint(capstone_bp)

if __name__ == "__main__":
    app.run(debug=True)