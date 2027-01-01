# Build from the frontend folder:
#   docker build -t tracechain-frontend --build-arg API_URL=https://your-api .
FROM node:24-slim
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
ARG API_URL=http://localhost:4000
ENV API_URL=$API_URL
RUN npm run build
CMD ["npm", "start"]
