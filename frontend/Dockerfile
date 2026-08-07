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

# Build the application with production API URL
ARG VITE_API_URL=/api/v1
ARG VITE_MINIO_ENDPOINT=http://105.106.158.164:9000
ENV VITE_API_URL=$VITE_API_URL
ENV VITE_MINIO_ENDPOINT=$VITE_MINIO_ENDPOINT
RUN npm run build

# Stage 2: Production image with nginx
FROM nginx:alpine

# Install curl for health check
RUN apk add --no-cache curl

# Copy built assets from builder stage
COPY --from=builder /app/dist /usr/share/nginx/html

# Copy nginx configuration
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
