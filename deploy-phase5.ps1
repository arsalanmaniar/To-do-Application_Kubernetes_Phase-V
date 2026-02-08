#!/bin/bash

# Phase 5 Deployment Script for Todo Chatbot
# This script deploys the complete Phase 5 setup with Dapr, Kafka, and advanced features

set -e  # Exit on any error

echo "🚀 Starting Phase 5 deployment for Todo Chatbot..."

# Check prerequisites
echo "🔍 Checking prerequisites..."
if ! command -v kubectl &> /dev/null; then
    echo "❌ kubectl is not installed. Please install kubectl first."
    exit 1
fi

if ! command -v helm &> /dev/null; then
    echo "❌ helm is not installed. Please install helm first."
    exit 1
fi

if ! command -v minikube &> /dev/null; then
    echo "❌ minikube is not installed. Please install minikube first."
    exit 1
fi

# Check if minikube is running
if ! minikube status &> /dev/null; then
    echo "❌ minikube is not running. Please start minikube first with 'minikube start'."
    exit 1
fi

echo "✅ Prerequisites check passed!"

# Install Dapr
echo "📦 Installing Dapr..."
helm repo add dapr https://dapr.github.io/helm-charts/
helm repo update
helm upgrade --install dapr dapr/dapr --namespace dapr-system --create-namespace --wait

# Wait for Dapr to be ready
kubectl wait --for=condition=ready pod -l app.kubernetes.io/name=dapr --namespace dapr-system --timeout=300s

echo "✅ Dapr installed successfully!"

# Install Strimzi Kafka Operator
echo "📦 Installing Strimzi Kafka Operator..."
kubectl create namespace kafka || true
kubectl apply -f https://strimzi.io/install/latest?namespace=kafka -n kafka

# Wait for Strimzi operator to be ready
kubectl wait --for=condition=ready pod -l name=strimzi-cluster-operator -n kafka --timeout=300s

echo "✅ Strimzi Kafka Operator installed successfully!"

# Create todo-chatbot namespace
echo "🌐 Creating todo-chatbot namespace..."
kubectl create namespace todo-chatbot || true

# Deploy Kafka cluster
echo "📡 Deploying Kafka cluster..."
kubectl apply -f ./k8s-manifests/strimzi-kafka.yaml

# Wait for Kafka to be ready
kubectl wait --for=condition=ready pod -l strimzi.io/name=todo-kafka-cluster-kafka -n todo-chatbot --timeout=600s

echo "✅ Kafka cluster deployed successfully!"

# Deploy PostgreSQL
echo "🗄️  Deploying PostgreSQL..."
kubectl apply -f ./k8s-manifests/postgresql-secret.yaml -n todo-chatbot
kubectl apply -f ./k8s-manifests/postgresql.yaml -n todo-chatbot

# Wait for PostgreSQL to be ready
kubectl wait --for=condition=ready pod -l app=postgresql -n todo-chatbot --timeout=300s

echo "✅ PostgreSQL deployed successfully!"

# Deploy Dapr components
echo "⚙️  Deploying Dapr components..."
kubectl apply -f ./dapr-components/ -n todo-chatbot

# Wait for Dapr components to be ready
sleep 10

echo "✅ Dapr components deployed successfully!"

# Deploy services
echo "🏗️  Deploying services..."
kubectl apply -f ./k8s-manifests/backend-service.yaml -n todo-chatbot
kubectl apply -f ./k8s-manifests/frontend-service.yaml -n todo-chatbot
kubectl apply -f ./k8s-manifests/notification-service.yaml -n todo-chatbot
kubectl apply -f ./k8s-manifests/recurring-task-service.yaml -n todo-chatbot

# Wait for services to be ready
kubectl wait --for=condition=ready pod -l app=todo-backend -n todo-chatbot --timeout=300s
kubectl wait --for=condition=ready pod -l app=todo-frontend -n todo-chatbot --timeout=300s
kubectl wait --for=condition=ready pod -l app=todo-notification -n todo-chatbot --timeout=300s
kubectl wait --for=condition=ready pod -l app=todo-recurring-task -n todo-chatbot --timeout=300s

echo "✅ Services deployed successfully!"

# Deploy Helm chart
echo "🚢 Deploying Helm chart..."
helm upgrade --install todo-chatbot-phase5 ./todo-chatbot-phase5 --namespace todo-chatbot --create-namespace --wait

echo "✅ Helm chart deployed successfully!"

# Port forward for testing
echo "🔌 Setting up port forwarding for testing..."
kubectl port-forward svc/todo-frontend 3000:3000 -n todo-chatbot &
kubectl port-forward svc/todo-backend 8000:8000 -n todo-chatbot &

echo "✅ Phase 5 deployment completed successfully!"
echo ""
echo "📊 Services are now available:"
echo "   Frontend: http://localhost:3000"
echo "   Backend:  http://localhost:8000"
echo ""
echo "🔧 To check the status of your deployments, run:"
echo "   kubectl get pods -n todo-chatbot"
echo "   kubectl get services -n todo-chatbot"
echo "   kubectl get daprcomponents -n todo-chatbot"
echo ""
echo "🧹 To clean up, run:"
echo "   helm uninstall todo-chatbot-phase5 -n todo-chatbot"
echo "   kubectl delete namespace todo-chatbot"
echo "   kubectl delete namespace kafka"
echo "   helm uninstall dapr -n dapr-system"