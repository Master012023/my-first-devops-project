from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>My DevOps Project</title>
        </head>
        <body style="text-align:center; font-family:Arial;">
            <h1>Welcome to My DevOps Project!</h1>
            <h2>CI/CD Pipeline Successful</h2>
            <p>Application: Python Flask</p>
            <p>Platform: Kubernetes:V1</p>
            <p>Status: Running Successfully</p>
        </body>
    </html>
    """

@app.route("/health")
def health():
    return jsonify(status="healthy")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
