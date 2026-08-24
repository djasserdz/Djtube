# Multi-stage build for Vue.js frontend
# Stage 1: Builder
FROM node:20-slim as builder

WORKDIR /app

# Copy package files
COPY package*.json ./

# Install dependencies
RUN npm install

# Copy source code
COPY . .

ARG VITE_API_URL=/api/v1
ARG VITE_MINIO_ENDPOINT=http://localhost:9000
ENV VITE_API_URL=$VITE_API_URL
ENV VITE_MINIO_ENDPOINT=$VITE_MINIO_ENDPOINT
RUN npm run build

FROM nginx:alpine

RUN apk add --no-cache curl

COPY --from=builder /app/dist /usr/share/nginx/html

COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
