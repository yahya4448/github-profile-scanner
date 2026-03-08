FROM node:18-alpine

WORKDIR /app

# Installer un serveur HTTP simple
RUN npm install -g http-server

# Copier les fichiers du frontend
COPY . .

# Exposer le port
EXPOSE 8080

# Démarrer le serveur
CMD ["http-server", "-p", "8080", "-c-1"]
