import os
import socket
import redis
from flask import Flask

app = Flask(__name__)
r = redis.Redis(host=os.getenv("REDIS_HOST", "redis"), port=6379, socket_connect_timeout=1)
HOST = socket.gethostname()

@app.route("/")
def home():
    try:
        count = r.incr("visits")
        return f"Hello from KSIT! Visits: {count} (served by {HOST})\n"
    except redis.exceptions.ConnectionError:
        return f"Hello from KSIT! Redis not connected yet (served by {HOST})\n"

@app.route("/health")
def health():
    return {"status": "ok"}
