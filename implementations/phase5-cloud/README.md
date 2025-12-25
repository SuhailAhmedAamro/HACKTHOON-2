# Phase V: Cloud-Native Deployment

Production-ready cloud-native deployment with event-driven architecture, Kafka, and Dapr.

## Architecture
```
┌──────────────────────────────────────────────┐
│   Cloud Kubernetes (DOKS/GCP/Azure)          │
│                                              │
│  ┌──────────────┐    ┌──────────────┐       │
│  │  Frontend    │◄───┤  Backend     │       │
│  │  Service     │    │  Service     │       │
│  └──────────────┘    └──────┬───────┘       │
│                             │                │
│  ┌──────────────────────────▼──────────┐    │
│  │       Dapr Sidecar                  │    │
│  │  ┌────────────┐  ┌──────────────┐   │    │
│  │  │  Pub/Sub   │  │ State Store  │   │    │
│  │  └─────┬──────┘  └──────────────┘   │    │
│  └────────┼──────────────────────────┘    │
│           │                            │
│  ┌────────▼────────┐                   │
│  │  Kafka/Redpanda │                   │
│  │  (Event Stream) │                   │
│  └─────────────────┘                   │
│                                        │
│  ┌─────────────────────────────────┐   │
│  │  Prometheus + Grafana + Loki    │   │
│  └─────────────────────────────────┘   │
└──────────────────────────────────────────────┘
```

## Features
- Event-driven architecture with Kafka
- Dapr for service mesh capabilities
- Multi-cloud support (DigitalOcean, GCP, Azure)
- CI/CD with GitHub Actions
- Advanced todo features:
  - Recurring tasks
  - Reminders and notifications
  - Priorities and tags
  - Search and filtering
- Monitoring and observability
- Auto-scaling
- High availability

## Technology Stack
- Kubernetes (DOKS, GKE, or AKS)
- Kafka/Redpanda (event streaming)
- Dapr (distributed application runtime)
- Prometheus (metrics)
- Grafana (dashboards)
- Loki (logging)
- GitHub Actions (CI/CD)

## Cloud Platforms

### DigitalOcean Kubernetes (DOKS)
```bash
doctl kubernetes cluster create todo-prod \
  --region nyc1 \
  --node-pool "name=workers;size=s-2vcpu-4gb;count=3"
```

### Google Kubernetes Engine (GKE)
```bash
gcloud container clusters create todo-prod \
  --zone us-central1-a \
  --num-nodes 3 \
  --machine-type n1-standard-2
```

### Azure Kubernetes Service (AKS)
```bash
az aks create \
  --resource-group todo-rg \
  --name todo-prod \
  --node-count 3 \
  --node-vm-size Standard_D2s_v3
```

## Project Structure
```
phase5-cloud/
├── kubernetes/
│   ├── digitalocean/
│   ├── gcp/
│   └── azure/
├── dapr/
│   ├── components/
│   ├── configurations/
│   └── subscriptions/
├── kafka/
│   ├── topics/
│   ├── producers/
│   ├── consumers/
│   └── schemas/
├── ci-cd/
│   ├── workflows/
│   ├── scripts/
│   └── secrets/
├── monitoring/
│   ├── prometheus/
│   ├── grafana/
│   └── loki/
├── advanced-features/
│   ├── recurring-tasks/
│   ├── reminders/
│   ├── priorities-tags/
│   └── search-filter/
├── docs/
├── CLAUDE.md
└── README.md
```

## Setup

### 1. Install Dapr
```bash
# Install Dapr CLI
wget -q https://raw.githubusercontent.com/dapr/cli/master/install/install.sh -O - | /bin/bash

# Initialize Dapr on Kubernetes
dapr init --kubernetes
```

### 2. Deploy Kafka/Redpanda
```bash
helm repo add redpanda https://charts.redpanda.com
helm install redpanda redpanda/redpanda
```

### 3. Configure Dapr Components
```bash
kubectl apply -f dapr/components/pubsub.yaml
kubectl apply -f dapr/components/statestore.yaml
```

### 4. Deploy Application
```bash
kubectl apply -f kubernetes/digitalocean/
# or
kubectl apply -f kubernetes/gcp/
# or
kubectl apply -f kubernetes/azure/
```

### 5. Setup Monitoring
```bash
# Install Prometheus
helm install prometheus prometheus-community/prometheus

# Install Grafana
helm install grafana grafana/grafana

# Install Loki
helm install loki grafana/loki-stack
```

## Event-Driven Features

### Kafka Topics
- `todo.todos.created`
- `todo.todos.updated`
- `todo.todos.completed`
- `todo.todos.deleted`
- `todo.reminders.triggered`

### Event Producers
Backend publishes events to Kafka when todos are modified.

### Event Consumers
- Notification service (sends reminders)
- Analytics service (tracks usage)
- Search indexer (updates search index)

## Advanced Features

### Recurring Tasks
```json
{
  "title": "Weekly team meeting",
  "recurring": {
    "pattern": "weekly",
    "dayOfWeek": "monday",
    "time": "10:00"
  }
}
```

### Reminders
```json
{
  "reminders": [
    {
      "type": "email",
      "before": "1 hour"
    },
    {
      "type": "push",
      "before": "15 minutes"
    }
  ]
}
```

### Priorities & Tags
```json
{
  "priority": "high",
  "tags": ["work", "urgent", "meeting"]
}
```

## CI/CD Pipeline

### GitHub Actions Workflow
```yaml
name: Deploy to Production
on:
  push:
    branches: [main]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Build and push images
      - name: Deploy to Kubernetes
      - name: Run smoke tests
```

## Monitoring

### Prometheus Metrics
- Request rate
- Response time
- Error rate
- Todo creation rate
- Active users

### Grafana Dashboards
- Application metrics
- Kubernetes cluster health
- Kafka lag monitoring
- Service performance

### Loki Logging
- Centralized log aggregation
- Log querying with LogQL
- Alert on error patterns

## Auto-scaling

### Horizontal Pod Autoscaler
```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: backend-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: backend
  minReplicas: 3
  maxReplicas: 10
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 70
```

## Specifications
Full specifications in:
- `../../specs/phases/phase5-cloud/01-kafka-events.md`
- `../../specs/phases/phase5-cloud/02-dapr-components.md`
- `../../specs/phases/phase5-cloud/03-cloud-deploy.md`
- `../../specs/phases/phase5-cloud/04-ci-cd.md`
- `../../specs/phases/phase5-cloud/05-advanced-features.md`

## Phase V Submission
- **Deadline**: January 18, 2026
- **Demo Video**: 90 seconds showing cloud deployment and advanced features
- **Requirements**: See docs/submission-checklist.md

## Production Checklist
- [ ] Multi-cloud deployment tested
- [ ] Event-driven architecture working
- [ ] All advanced features implemented
- [ ] Monitoring and alerting configured
- [ ] CI/CD pipeline functional
- [ ] Auto-scaling tested
- [ ] Load testing completed
- [ ] Security audit passed
- [ ] Documentation complete

## License
MIT License
