from flask import Flask
from redis import Redis
import os

app = Flask(__name__)
# On récupère l'hôte Redis depuis une variable d'environnement (configurée dans le YAML)
redis_host = os.getenv('REDIS_HOST', 'localhost')
redis = Redis(host=redis_host, port=6379)

@app.route('/')
def hello():
    count = redis.incr('hits')
    return f"<h2>Salut ! Je suis ton microservice personnalisé.</h2>" \
           f"Cette page a été vue <b>{count}</b> fois."

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
