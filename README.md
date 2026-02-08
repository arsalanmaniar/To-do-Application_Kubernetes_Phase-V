# Todo Chatbot Phase 5 - Advanced Cloud Deployment

Welcome to Phase 5 of the Todo Chatbot project! This phase introduces advanced cloud-native features including event-driven architecture with Kafka, Dapr integration, and production-grade deployment capabilities.

## 🚀 Features

- **Event-Driven Architecture**: Using Apache Kafka for reliable event streaming
- **Dapr Integration**: Distributed Application Runtime for microservice building blocks
- **Advanced Task Management**: Recurring tasks, due dates, reminders, priorities, tags, filter/sort
- **Production-Grade Deployment**: Helm charts, Kubernetes manifests, CI/CD pipelines
- **Monitoring & Observability**: Logging, metrics, and tracing setup

## 📁 Directory Structure

```
hackathon-phase-5/
├── todo-chatbot-phase5/           # Updated Helm charts for Phase 5
│   ├── Chart.yaml
│   ├── values.yaml
│   └── templates/
├── dapr-components/               # Dapr component definitions
│   ├── pubsub-kafka.yaml
│   ├── statestore-postgresql.yaml
│   ├── secrets-kubernetes.yaml
│   ├── dapr-jobs.yaml
│   └── dapr-config.yaml
├── k8s-manifests/                 # Kubernetes manifests
│   ├── strimzi-kafka.yaml
│   ├── kafka-topic.yaml
│   ├── postgresql.yaml
│   ├── postgresql-secret.yaml
│   ├── backend-service.yaml
│   ├── frontend-service.yaml
│   ├── notification-service.yaml
│   └── recurring-task-service.yaml
├── python-snippets/               # Python code for Dapr/Kafka interactions
│   ├── publish-to-kafka.py
│   ├── consume-from-kafka.py
│   ├── scheduled-reminders.py
│   ├── state-management.py
│   └── secret-management.py
├── .github/workflows/             # GitHub Actions workflows
│   └── phase5-cicd.yml
├── deploy-phase5.bat              # Windows deployment script
├── deploy-phase5.ps1              # PowerShell deployment script
└── utility-commands.txt           # Helpful utility commands
```

## 🛠️ Deployment Instructions

### Prerequisites

- Docker
- Minikube
- kubectl
- Helm
- Dapr CLI

### Local Deployment with Minikube

1. Start Minikube:
   ```bash
   minikube start
   ```

2. Run the deployment script:
   ```bash
   # On Windows
   deploy-phase5.bat
   
   # On Linux/Mac
   chmod +x deploy-phase5.sh
   ./deploy-phase5.sh
   ```

### Production Deployment

For production deployment to AKS/GKE, update the `values.yaml` file with production-specific configurations and use the same Helm chart.

## 🐳 Services Overview

- **Backend API**: FastAPI application handling business logic
- **Frontend UI**: Next.js application for user interface
- **Notification Service**: Handles user notifications
- **Recurring Task Service**: Manages recurring tasks
- **Kafka**: Event streaming platform
- **PostgreSQL**: Primary database
- **Dapr**: Distributed application runtime

## 🔧 Dapr Components

- **Pub/Sub (Kafka)**: For event-driven communication
- **State Store (PostgreSQL)**: For persistent state management
- **Secret Store (Kubernetes)**: For secure credential management
- **Bindings (Cron)**: For scheduled tasks and reminders

## 🚀 CI/CD Pipeline

The GitHub Actions workflow handles:
- Automated testing of backend and frontend
- Building and pushing Docker images
- Deploying to Kubernetes cluster
- Verification of deployment

## 📝 Usage Examples

### Python Snippets

The `python-snippets/` directory contains examples for:
- Publishing events to Kafka via Dapr
- Consuming events from Kafka via Dapr
- Managing scheduled reminders
- State management with Dapr
- Secret management with Dapr

## 🧹 Cleanup

To remove the deployment:
```bash
helm uninstall todo-chatbot-phase5 -n todo-chatbot
kubectl delete namespace todo-chatbot
kubectl delete namespace kafka
helm uninstall dapr -n dapr-system
```

## 🤝 Contributing

Feel free to submit issues and enhancement requests via the issue tracker.

## 📜 License

This project is licensed under the MIT License.