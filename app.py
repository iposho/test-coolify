from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def index():
    hostname = os.environ.get("HOSTNAME", "unknown")
    return f"""
    <h1>Coolify Deploy Works!</h1>
    <p>Hostname: {hostname}</p>
    <p>Environment: {os.environ.get('APP_ENV', 'production')}</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
