# Build from the repository root:
#   docker build -f apps/api/Dockerfile .
FROM node:24-slim
RUN apt-get update && apt-get install -y openssl
WORKDIR /app
COPY package*.json ./
COPY apps/api/package.json apps/api/
COPY apps/web/package.json apps/web/
RUN npm ci -w api
COPY apps/api apps/api
RUN npm run build -w api
CMD ["npm", "start", "-w", "api"]
