
from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>AWS CI/CD Project</h1>
    <h2>Application deployed successfully!</h2>
    <p>Powered by Python Flask and AWS.</p>
    <p>Deployment Version: v1</p>
    """

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "AWS CI/CD Demo",
        "version": "v1"
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
