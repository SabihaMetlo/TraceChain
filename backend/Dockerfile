# Build from the backend folder:  docker build -t tracechain-backend .
FROM node:24-slim
RUN apt-get update && apt-get install -y openssl
WORKDIR /app
COPY package*.json ./
COPY prisma prisma
RUN npm ci
COPY . .
RUN npm run build
CMD ["npm", "start"]
