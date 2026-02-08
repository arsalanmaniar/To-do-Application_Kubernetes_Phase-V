@echo off
REM Phase 5 Deployment Script for Todo Chatbot (Windows Batch)
REM This script deploys the complete Phase 5 setup with Dapr, Kafka, and advanced features

echo 🚀 Starting Phase 5 deployment for Todo Chatbot...

REM Check prerequisites
echo 🔍 Checking prerequisites...

where kubectl >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo ❌ kubectl is not installed. Please install kubectl first.
    exit /b 1
)

where helm >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo ❌ helm is not installed. Please install helm first.
    exit /b 1
)

where minikube >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo ❌ minikube is not installed. Please install minikube first.
    exit /b 1
)

REM Check if minikube is running
minikube status >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo ❌ minikube is not running. Please start minikube first with 'minikube start'.
    exit /b 1
)

echo ✅ Prerequisites check passed!

REM Install Dapr
echo 📦 Installing Dapr...
helm repo add dapr https://dapr.github.io/helm-charts/
helm repo update
helm upgrade --install dapr dapr/dapr --namespace dapr-system --create-namespace --wait

REM Wait for Dapr to be ready
kubectl wait --for=condition=ready pod -l app.kubernetes.io/name=dapr --namespace dapr-system --timeout=300s

echo ✅ Dapr installed successfully!

REM Install Strimzi Kafka Operator
echo 📦 Installing Strimzi Kafka Operator...
kubectl create namespace kafka 2>nul
kubectl apply -f https://strimzi.io/install/latest?namespace=kafka -n kafka

REM Wait for Strimzi operator to be ready
kubectl wait --for=condition=ready pod -l name=strimzi-cluster-operator -n kafka --timeout=300s

echo ✅ Strimzi Kafka Operator installed successfully!

REM Create todo-chatbot namespace
echo 🌐 Creating todo-chatbot namespace...
kubectl create namespace todo-chatbot 2>nul

REM Deploy Kafka cluster
echo 📡 Deploying Kafka cluster...
kubectl apply -f .\k8s-manifests\strimzi-kafka.yaml

REM Wait for Kafka to be ready
kubectl wait --for=condition=ready pod -l strimzi.io/name=todo-kafka-cluster-kafka -n todo-chatbot --timeout=600s

echo ✅ Kafka cluster deployed successfully!

REM Deploy PostgreSQL
echo 🗄️  Deploying PostgreSQL...
kubectl apply -f .\k8s-manifests\postgresql-secret.yaml -n todo-chatbot
kubectl apply -f .\k8s-manifests\postgresql.yaml -n todo-chatbot

REM Wait for PostgreSQL to be ready
kubectl wait --for=condition=ready pod -l app=postgresql -n todo-chatbot --timeout=300s

echo ✅ PostgreSQL deployed successfully!

REM Deploy Dapr components
echo ⚙️  Deploying Dapr components...
kubectl apply -f .\dapr-components\ -n todo-chatbot

REM Wait for Dapr components to be ready
timeout /t 10 /nobreak >nul

echo ✅ Dapr components deployed successfully!

REM Deploy services
echo 🏗️  Deploying services...
kubectl apply -f .\k8s-manifests\backend-service.yaml -n todo-chatbot
kubectl apply -f .\k8s-manifests\frontend-service.yaml -n todo-chatbot
kubectl apply -f .\k8s-manifests\notification-service.yaml -n todo-chatbot
kubectl apply -f .\k8s-manifests\recurring-task-service.yaml -n todo-chatbot

REM Wait for services to be ready
kubectl wait --for=condition=ready pod -l app=todo-backend -n todo-chatbot --timeout=300s
kubectl wait --for=condition=ready pod -l app=todo-frontend -n todo-chatbot --timeout=300s
kubectl wait --for=condition=ready pod -l app=todo-notification -n todo-chatbot --timeout=300s
kubectl wait --for=condition=ready pod -l app=todo-recurring-task -n todo-chatbot --timeout=300s

echo ✅ Services deployed successfully!

REM Deploy Helm chart
echo 🚢 Deploying Helm chart...
helm upgrade --install todo-chatbot-phase5 .\todo-chatbot-phase5 --namespace todo-chatbot --create-namespace --wait

echo ✅ Helm chart deployed successfully!

REM Port forward for testing
echo 🔌 Setting up port forwarding for testing...
start kubectl port-forward svc/todo-frontend 3000:3000 -n todo-chatbot
start kubectl port-forward svc/todo-backend 8000:8000 -n todo-chatbot

echo ✅ Phase 5 deployment completed successfully!
echo.
echo 📊 Services are now available:
echo    Frontend: http://localhost:3000
echo    Backend:  http://localhost:8000
echo.
echo 🔧 To check the status of your deployments, run:
echo    kubectl get pods -n todo-chatbot
echo    kubectl get services -n todo-chatbot
echo    kubectl get daprcomponents -n todo-chatbot
echo.
echo 🧹 To clean up, run:
echo    helm uninstall todo-chatbot-phase5 -n todo-chatbot
echo    kubectl delete namespace todo-chatbot
echo    kubectl delete namespace kafka
echo    helm uninstall dapr -n dapr-system