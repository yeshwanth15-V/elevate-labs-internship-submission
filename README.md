# Elevate Labs Internship Projects

A collection of two practical projects completed as part of the Elevate Labs internship.

## Projects

### Project 1: IncidentFlow
IT Incident Management & Operations Platform

A web-based incident management system that helps teams create, assign, track and resolve IT incidents.

**Technologies:** Python, Flask, PostgreSQL, SQLAlchemy, Docker, GitHub Actions, Caddy.

**Features:**
- Role-Based Access Control
- Incident creation and assignment
- SLA tracking and monitoring
- Search, filtering and pagination
- Analytics dashboard
- Activity history

[View IncidentFlow](./Project-1-IncidentFlow)

### Project 2: Self-Healing Infrastructure
Automated Infrastructure Monitoring & Recovery

An infrastructure automation project that detects NGINX service failures and automatically recovers the service using monitoring alerts and Ansible.

**Technologies:** Prometheus, Alertmanager, Ansible, Flask, Docker, NGINX, Blackbox Exporter, Node Exporter.

**Features:**
- HTTP health monitoring
- Prometheus alert rules
- Alertmanager webhook integration
- Automated NGINX recovery using Ansible
- Recovery logs and monitoring dashboards

[View Self-Healing Infrastructure](./Project-2-Self-Healing-Infrastructure)

## Repository Structure

```text
elevate-labs-internship-submission/
├── Project-1-IncidentFlow/
└── Project-2-Self-Healing-Infrastructure/

## Step 2 – Create root `.gitignore`

```bash
cat > .gitignore <<'EOF'
.env
.env.*
!.env.example

venv/
.venv/
__pycache__/
*.py[cod]
*.log
instance/
.DS_Store
Thumbs.db
