# On part d'une version légère de Python
FROM python:3.9-slim

# On définit le dossier de travail dans le conteneur
WORKDIR /app

# On copie les fichiers de notre projet
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app.py .

# On expose le port 5000 (celui de Flask)
EXPOSE 5000

# La commande de lancement
CMD ["python", "app.py"]
