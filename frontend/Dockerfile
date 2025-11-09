FROM node:20-alpine
WORKDIR /app
COPY package.json package-lock.json* ./
RUN npm install --legacy-peer-deps || npm install --legacy-peer-deps
COPY . .
ENV VITE_API_BASE_URL=http://backend:8000
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0"]
