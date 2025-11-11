# Docker Setup Guide

This guide covers running the Job Resource Analyzer API using Docker.

## Prerequisites

- Docker installed ([Get Docker](https://docs.docker.com/get-docker/))
- Docker Compose installed (included with Docker Desktop)
- API keys for OpenAI, Firecrawl, and SerpAPI

## Quick Start

### 1. Configure Environment Variables

Copy the example environment file and add your API keys:

```bash
cp .env.example .env
```

Edit `.env` and add your actual API keys:
```env
OPENAI_API_KEY=sk-your-actual-key-here
FIRECRAWL_API_KEY=fc-your-actual-key-here
SERP_API_KEY=your-actual-key-here
```

### 2. Build and Run with Docker Compose

```bash
# Build and start the container
docker-compose up --build

# Or run in detached mode (background)
docker-compose up -d
```

The API will be available at: **http://localhost:8000**

### 3. Access the API

- **API Root**: http://localhost:8000
- **Interactive Docs**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## Docker Commands

### Basic Operations

```bash
# Start containers
docker-compose up

# Start in background
docker-compose up -d

# Stop containers
docker-compose down

# View logs
docker-compose logs

# Follow logs in real-time
docker-compose logs -f

# Restart containers
docker-compose restart

# Rebuild containers (after code changes)
docker-compose up --build
```

### Development

```bash
# Build without cache (fresh build)
docker-compose build --no-cache

# View running containers
docker-compose ps

# Execute commands in running container
docker-compose exec api bash

# View resource usage
docker stats job-resource-analyzer
```

### Cleanup

```bash
# Stop and remove containers
docker-compose down

# Remove containers and volumes
docker-compose down -v

# Remove containers, volumes, and images
docker-compose down -v --rmi all

# Remove all unused Docker resources
docker system prune -a
```

## Building with Docker (without Compose)

If you prefer to use Docker directly:

```bash
# Build the image
docker build -t job-resource-analyzer .

# Run the container
docker run -d \
  --name job-resource-analyzer \
  -p 8000:8000 \
  --env-file .env \
  job-resource-analyzer

# View logs
docker logs job-resource-analyzer

# Stop the container
docker stop job-resource-analyzer

# Remove the container
docker rm job-resource-analyzer
```

## Production Deployment

For production deployment, consider these changes:

### 1. Update docker-compose.yml

Comment out the volume mounts for code (development only):

```yaml
volumes:
  # Mount code for development (comment out for production)
  # - ./main.py:/app/main.py
  # - ./job_resource_agent.py:/app/job_resource_agent.py
```

### 2. Use Production-Ready Settings

Create a `docker-compose.prod.yml`:

```yaml
version: '3.8'

services:
  api:
    build:
      context: .
      dockerfile: Dockerfile
    container_name: job-resource-analyzer
    ports:
      - "8000:8000"
    environment:
      - OPENAI_API_KEY=${OPENAI_API_KEY}
      - FIRECRAWL_API_KEY=${FIRECRAWL_API_KEY}
      - SERP_API_KEY=${SERP_API_KEY}
    env_file:
      - .env
    restart: always
    healthcheck:
      test: ["CMD", "python", "-c", "import requests; requests.get('http://localhost:8000/health', timeout=5)"]
      interval: 30s
      timeout: 10s
      retries: 3
      start_period: 40s
    networks:
      - app-network
    deploy:
      resources:
        limits:
          cpus: '1'
          memory: 1G

networks:
  app-network:
    driver: bridge
```

Run with:
```bash
docker-compose -f docker-compose.prod.yml up -d
```

### 3. Security Best Practices

- Never commit `.env` files
- Use Docker secrets for sensitive data
- Run as non-root user (already configured)
- Keep base images updated
- Scan images for vulnerabilities:
  ```bash
  docker scan job-resource-analyzer
  ```

## Troubleshooting

### Container won't start

Check logs:
```bash
docker-compose logs api
```

### API keys not working

Verify environment variables are loaded:
```bash
docker-compose exec api env | grep API_KEY
```

### Port already in use

Change the port in `docker-compose.yml`:
```yaml
ports:
  - "8080:8000"  # Use 8080 instead of 8000
```

### Out of memory

Increase memory limits in docker-compose.yml or Docker Desktop settings.

### Permission denied errors

The container runs as non-root user (appuser). Check file permissions if mounting volumes.

## Health Check

The container includes a health check that runs every 30 seconds:

```bash
# Check container health
docker inspect --format='{{.State.Health.Status}}' job-resource-analyzer

# View health check logs
docker inspect --format='{{json .State.Health}}' job-resource-analyzer | jq
```

## Monitoring

### View Resource Usage

```bash
docker stats job-resource-analyzer
```

### View Logs with Timestamps

```bash
docker-compose logs -f --timestamps
```

### Export Logs

```bash
docker-compose logs > app-logs.txt
```

## Environment Variables

All environment variables can be set in `.env` file:

| Variable | Required | Description |
|----------|----------|-------------|
| `OPENAI_API_KEY` | Yes | OpenAI API key for GPT models |
| `FIRECRAWL_API_KEY` | Yes | Firecrawl API key for web scraping |
| `SERP_API_KEY` | Yes | SerpAPI key for search |

## Networking

The application uses a bridge network (`app-network`). To connect other services:

```yaml
services:
  nginx:
    image: nginx
    networks:
      - app-network
```

## Volume Persistence

Currently, no volumes are persisted. To add data persistence:

```yaml
volumes:
  - ./data:/app/data
```

## Support

For issues related to:
- **Docker**: Check [Docker documentation](https://docs.docker.com/)
- **Application**: See main README.md
- **API**: Visit http://localhost:8000/docs

