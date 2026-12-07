# Build stage
FROM oven/bun:1.4.3-alpine AS builder

WORKDIR /app

ENV NODE_ENV=production

# Build-time environment variables
ARG CLOUDFLARE_ANALYTICS_TOKEN
ENV CLOUDFLARE_ANALYTICS_TOKEN=$CLOUDFLARE_ANALYTICS_TOKEN

# Copy package files
COPY package.json bun.lock ./

# Install dependencies
RUN bun install --frozen-lockfile

# Copy source code
COPY . .

# Build the application
RUN bun run build

# Production stage
FROM nginx:alpine AS production

# Install curl for health check
RUN apk add --no-cache curl

# Copy built files from builder stage
COPY --from=builder /app/dist /usr/share/nginx/html

# Copy nginx configuration if needed
# COPY nginx.conf /etc/nginx/nginx.conf

# Add health check to validate container is serving content
HEALTHCHECK --interval=60s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:80/ || exit 1

# Expose port
EXPOSE 80

# Start nginx
CMD ["nginx", "-g", "daemon off;"]