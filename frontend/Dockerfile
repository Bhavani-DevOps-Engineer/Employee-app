# nginx that runs as a non-root user and listens on 8080
FROM nginxinc/nginx-unprivileged:1.27-alpine

COPY index.html /usr/share/nginx/html/index.html
# Files in /etc/nginx/templates/ get ${VARS} filled in at start-up
COPY default.conf.template /etc/nginx/templates/default.conf.template

# Default backend address; override with -e BACKEND_URL=... or in compose/Kubernetes
ENV BACKEND_URL=http://backend:5000

EXPOSE 8080

HEALTHCHECK --interval=15s --timeout=3s --start-period=5s --retries=3 \
  CMD wget -qO- http://127.0.0.1:8080/nginx-health || exit 1
