from flask import Flask
import socket
import datetime

app = Flask(__name__)

request_count = 0

@app.route("/")
def home():
    global request_count
    request_count += 1

    hostname = socket.gethostname()
    now = datetime.datetime.utcnow()

    return f"""
    <h1> DevOps Flask App</h1>
    <p><b>Hostname:</b> {hostname}</p>
    <p><b>UTC Time:</b> {now}</p>
    <p><b>Request Count:</b> {request_count}</p>
    <p>Running on AWS EC2 + Docker</p>
    """

@app.route("/health")
def health():
    return {"status": "ok", "service": "flask-devops-app"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
