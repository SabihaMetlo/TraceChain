# Runs on the AWS server. Build from the backend folder:  docker build -t tracechain-backend .
FROM node:24-slim
RUN apt-get update \
  && apt-get install -y --no-install-recommends openssl ca-certificates \
  && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY package*.json ./
COPY prisma prisma
RUN npm ci
COPY . .
RUN npm run build
ENV NODE_ENV=production
USER node
EXPOSE 4000
CMD ["node", "dist/server.js"]
