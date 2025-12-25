# Phase IV: Local Kubernetes Deployment

Deploy the todo application on local Kubernetes using Minikube with Docker and Helm.

## Architecture
```
┌─────────────────────────────┐
│   Minikube Cluster          │
│                             │
│  ┌──────────────────────┐   │
│  │  Ingress Controller  │   │
│  └──────────┬───────────┘   │
│             │               │
│  ┌──────────▼───────────┐   │
│  │  Frontend Service    │   │
│  │  (Next.js Pods)      │   │
│  └──────────┬───────────┘   │
│             │               │
│  ┌──────────▼───────────┐   │
│  │  Backend Service     │   │
│  │  (FastAPI Pods)      │   │
│  └──────────┬───────────┘   │
│             │               │
│  ┌──────────▼───────────┐   │
│  │  PostgreSQL Service  │   │
│  │  (StatefulSet)       │   │
│  └──────────────────────┘   │
└─────────────────────────────┘
```

## Features
- Containerized application deployment
- Kubernetes manifests
- Helm charts for templating
- Local deployment with Minikube
- Service discovery
- ConfigMaps and Secrets
- Persistent volumes
- Health checks and readiness probes
- kubectl-ai for intelligent management

## Technology Stack
- Docker & Docker Compose
- Kubernetes
- Minikube
- Helm 3
- kubectl-ai
- k9s (optional)

## Prerequisites
- Docker installed
- Minikube installed
- kubectl installed
- Helm 3 installed
- kubectl-ai (optional)

## Installation

### 1. Start Minikube
```bash
minikube start --cpus 4 --memory 8192
minikube addons enable ingress
```

### 2. Build Docker Images
```bash
# Build frontend
docker build -t todo-frontend:latest ../phase2-web/frontend

# Build backend
docker build -t todo-backend:latest ../phase2-web/backend

# Load images into Minikube
minikube image load todo-frontend:latest
minikube image load todo-backend:latest
```

### 3. Deploy with Kubectl
```bash
# Apply manifests
kubectl apply -f kubernetes/manifests/namespace.yaml
kubectl apply -f kubernetes/manifests/configmap.yaml
kubectl apply -f kubernetes/manifests/secrets.yaml
kubectl apply -f kubernetes/manifests/postgres.yaml
kubectl apply -f kubernetes/manifests/backend.yaml
kubectl apply -f kubernetes/manifests/frontend.yaml
kubectl apply -f kubernetes/manifests/ingress.yaml
```

### 4. Or Deploy with Helm
```bash
cd helm
helm install todo-app ./todo-app
```

### 5. Access Application
```bash
# Get Minikube IP
minikube ip

# Add to /etc/hosts
echo "$(minikube ip) todo.local" | sudo tee -a /etc/hosts

# Open in browser
open http://todo.local
```

## Project Structure
```
phase4-local-k8s/
├── kubernetes/
│   └── manifests/
│       ├── namespace.yaml
│       ├── configmap.yaml
│       ├── secrets.yaml
│       ├── postgres.yaml
│       ├── backend.yaml
│       ├── frontend.yaml
│       └── ingress.yaml
├── helm/
│   └── todo-app/
│       ├── Chart.yaml
│       ├── values.yaml
│       └── templates/
├── scripts/
│   ├── deploy-minikube.sh
│   ├── setup-kubectl-ai.sh
│   └── test-deployment.sh
├── docs/
├── CLAUDE.md
└── README.md
```

## Kubernetes Resources

### Deployments
- Frontend (3 replicas)
- Backend (3 replicas)

### Services
- Frontend (ClusterIP)
- Backend (ClusterIP)
- PostgreSQL (ClusterIP)

### StatefulSet
- PostgreSQL with persistent volume

### Ingress
- Routes external traffic
- Hostname: todo.local

### ConfigMap
- Environment variables
- Configuration data

### Secrets
- Database credentials
- JWT secrets
- API keys

## Helm Charts

### Install
```bash
helm install todo-app ./helm/todo-app
```

### Upgrade
```bash
helm upgrade todo-app ./helm/todo-app
```

### Uninstall
```bash
helm uninstall todo-app
```

### Customize
```bash
helm install todo-app ./helm/todo-app \
  --set frontend.replicas=5 \
  --set backend.replicas=5
```

## kubectl-ai Usage

### Install
```bash
./scripts/setup-kubectl-ai.sh
```

### Examples
```bash
# Scale deployment
kubectl-ai "scale frontend to 5 replicas"

# Check pod status
kubectl-ai "show me unhealthy pods"

# Get logs
kubectl-ai "get logs from backend pods"
```

## Monitoring

### View Pods
```bash
kubectl get pods -n todo-app
```

### View Services
```bash
kubectl get services -n todo-app
```

### View Logs
```bash
kubectl logs -f deployment/backend -n todo-app
```

### Port Forward
```bash
kubectl port-forward svc/frontend 3000:3000 -n todo-app
kubectl port-forward svc/backend 8000:8000 -n todo-app
```

## Troubleshooting

### Pods not starting
```bash
kubectl describe pod <pod-name> -n todo-app
kubectl logs <pod-name> -n todo-app
```

### Service not accessible
```bash
kubectl get svc -n todo-app
kubectl describe svc <service-name> -n todo-app
```

### Database connection issues
```bash
kubectl exec -it <backend-pod> -n todo-app -- env | grep DATABASE
```

## Specifications
Full specifications in:
- `../../specs/phases/phase4-local-k8s/01-docker-config.md`
- `../../specs/phases/phase4-local-k8s/02-kubernetes.md`
- `../../specs/phases/phase4-local-k8s/03-helm-charts.md`
- `../../specs/phases/phase4-local-k8s/04-minikube.md`

## Phase IV Submission
- **Deadline**: January 4, 2026
- **Demo Video**: 90 seconds showing Kubernetes deployment
- **Requirements**: See docs/submission-checklist.md

## Next Phase
- Phase V: Cloud-native deployment with Kafka and Dapr

## License
MIT License
