# Self-Healing Infrastructure

Automated infrastructure monitoring and recovery using Prometheus, Alertmanager, Flask, Ansible, Docker and NGINX.

## Overview
Detects NGINX failures and automatically recovers the service using Ansible automation.

## Architecture
NGINX → Blackbox Exporter → Prometheus → Alertmanager → Flask Webhook → Ansible → Docker Restart → NGINX Recovered

## Technology Stack
- Prometheus - Monitoring
- Alertmanager - Alert management
- Blackbox Exporter - HTTP health checks
- Node Exporter - System metrics
- Flask - Webhook receiver
- Ansible - Automated recovery
- Docker Compose - Container management
- NGINX - Monitored service

## Setup
```bash
docker compose up -d
source .venv/bin/activate
pip install Flask
python webhook.py
```

## Service URLs
- NGINX: http://localhost:8080
- Prometheus: http://localhost:9090
- Alertmanager: http://localhost:9093
- Flask health: http://localhost:5000/health

## Recovery Test
1. Stop NGINX: docker stop self-healing-nginx
2. Wait for Prometheus to detect the failure.
3. Alertmanager forwards the alert to Flask.
4. Flask triggers the Ansible playbook.
5. Ansible restarts NGINX.
6. Verify with curl -I http://localhost:8080

## Alert Rules
- NginxDown: Automatically restarts NGINX.
- HighCPU: Logs high CPU alerts; no automatic recovery configured.

## Screenshots
See the screenshots directory for monitoring and recovery evidence.

## Author
Yeshwanth V
