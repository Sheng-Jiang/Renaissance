FROM node:22-alpine

WORKDIR /app
ENV NODE_ENV=production \
    PORT=8080

# Copy only runtime files (zero dev bloat, zero secrets baked in)
COPY lib/ ./lib/
COPY public/ ./public/
COPY server.mjs ./server.mjs

USER node
EXPOSE 8080

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s \
  CMD wget -qO- http://localhost:8080/healthz || exit 1

CMD ["node", "server.mjs"]

