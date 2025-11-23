# Three-Tier Application

Simple three-tier web app: PostgreSQL database, Flask API backend, and Nginx frontend. All containerized with Docker, deployable to Kubernetes.

## Components

- Frontend: HTML/JavaScript CRUD interface served by Nginx
- Backend: Flask API with 4-layer architecture using SQLAlchemy
- Database: PostgreSQL

## Prerequisites

- Docker and Docker Compose
- kubectl
- Kubernetes cluster 

## Project Structure

```
three-tier/
├── frontend/          # HTML and Dockerfile
├── backend/           # Flask app
│   ├── app.py
│   ├── config.py
│   ├── database.py
│   ├── models.py
│   ├── data_access.py
│   ├── controllers/
│   ├── services/
│   └── routes/
├── db/                # PostgreSQL setup
├── k8s/               # Kubernetes manifests
└── docker-compose.yml
```

## Local Testing

Run with Docker Compose:

```bash
docker compose up --build
```

Access at:
- Frontend: http://localhost:8080
- Backend: http://localhost:5000

Stop: `docker compose down`

Database uses port 5433 (not 5432) to avoid conflicts.

## Kubernetes Deployment

### Create Cluster (if needed)

For local testing with kind:

```bash
curl -Lo ./kind https://kind.sigs.k8s.io/dl/v0.20.0/kind-linux-amd64
chmod +x ./kind
sudo mv ./kind /usr/local/bin/kind
kind create cluster --name three-tier-cluster
kubectl get nodes
```

### Deploy

```bash
# Build images
docker build -t three-tier-backend:latest ./backend
docker build -t three-tier-frontend:latest ./frontend

# Load into kind cluster
kind load docker-image three-tier-backend:latest three-tier-frontend:latest

# Deploy
kubectl apply -f k8s/

# Wait for ready
kubectl wait --for=condition=available --timeout=300s deployment/postgres-deployment
kubectl wait --for=condition=available --timeout=300s deployment/backend-deployment
kubectl wait --for=condition=available --timeout=300s deployment/frontend-deployment

# Check status
kubectl get pods
kubectl get services
```

### Access

Port forwarding:
```bash
kubectl port-forward service/frontend-service 8080:80
kubectl port-forward service/backend-service 5000:5000
```
Open http://localhost:8080

Or use NodePort (get node IP first):
- Frontend: `http://<node-ip>:30080`
- Backend: `http://<node-ip>:30081`

## API Endpoints

- `GET /messages` - List all messages
- `GET /messages/<id>` - Get message by ID
- `POST /messages` - Create message (`{"text": "message"}`)
- `PUT /messages/<id>` - Update message
- `DELETE /messages/<id>` - Delete message
- `GET /health` - Health check

## Tech Stack

- Frontend: HTML, JavaScript, Nginx
- Backend: Python, Flask, SQLAlchemy, Flask-CORS
- Database: PostgreSQL 15
- Docker for containerization
- Kubernetes for orchestration

## Backend Architecture

4 layers:
- Routes: API endpoints
- Controllers: Request/response handling
- Services: Business logic
- Data Access: SQLAlchemy database operations

BaseDataAccess class manages database sessions automatically.

## Cloud Deployment

Steps for cloud (GCP/AWS/Azure):
1. Push images to registry (GCR/ECR/ACR)
2. Update image paths in YAML files
3. Set `imagePullPolicy: Always`
4. Change frontend service to LoadBalancer
5. Deploy: `kubectl apply -f k8s/`

## Troubleshooting

Pods not starting:
- `kubectl logs <pod-name>`
- `kubectl describe pod <pod-name>`
- Make sure images are loaded (local) or in registry (cloud)

Database connection:
- `kubectl get svc postgres-service`
- `kubectl logs -l app=backend`

Frontend issues:
- Verify backend service exists
- CORS is enabled

## Cleanup

Docker Compose:
```bash
docker compose down
docker compose down -v
```

Kubernetes:
```bash
kubectl delete -f k8s/
```

Kind cluster:
```bash
kind delete cluster --name three-tier-cluster
```
