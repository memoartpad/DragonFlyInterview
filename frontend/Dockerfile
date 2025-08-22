# Stage 1: Build
FROM node:20-alpine AS builder

WORKDIR /app

# Copy package.json & lock file
COPY package.json package-lock.json* ./

# Install dependencies
RUN npm ci --frozen-lockfile

# Copy all source code
COPY . .

# Build Next.js app
RUN npm run build

# Stage 2: Production image
FROM node:20-alpine AS runner

WORKDIR /app

# Copy package.json and node_modules from builder
COPY --from=builder /app/package.json ./package.json
COPY --from=builder /app/node_modules ./node_modules

# Copy built Next.js app and public folder
COPY --from=builder /app/.next ./.next
COPY --from=builder /app/public ./public

# Set environment variable for production
ENV NODE_ENV=production
EXPOSE 3000

# Start Next.js
CMD ["npm", "start"]
