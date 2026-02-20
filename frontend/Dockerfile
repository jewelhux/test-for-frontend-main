ARG NODE_IMAGE=node:20-alpine
ARG NGINX_IMAGE=nginx:1.27-alpine

FROM ${NODE_IMAGE} AS build

WORKDIR /app

ARG NPM_REGISTRY=https://registry.npmjs.org/
ARG HTTP_PROXY
ARG HTTPS_PROXY
ARG NO_PROXY

ENV npm_config_fetch_retries=6 \
    npm_config_fetch_retry_factor=2 \
    npm_config_fetch_retry_maxtimeout=120000 \
    npm_config_fetch_retry_mintimeout=20000 \
    npm_config_network_timeout=180000 \
    npm_config_audit=false \
    npm_config_fund=false

COPY package.json ./
RUN npm config set registry ${NPM_REGISTRY} \
    && i=1; until [ $i -gt 5 ]; do npm install --no-package-lock && break; echo "npm install failed, retry $i/5"; i=$((i+1)); sleep 10; done \
    && if [ $i -gt 5 ]; then echo "npm install failed after retries"; exit 1; fi

COPY . .
RUN npm run build

FROM ${NGINX_IMAGE}

RUN apk add --no-cache gettext

COPY --from=build /app/dist /usr/share/nginx/html
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY env-config.template.js /usr/share/nginx/html/env-config.template.js
COPY docker-entrypoint.sh /docker-entrypoint.sh

RUN chmod +x /docker-entrypoint.sh

EXPOSE 80

ENTRYPOINT ["/docker-entrypoint.sh"]
