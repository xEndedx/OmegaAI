#!/bin/bash

# Quantum Evolution Core Deployment Script
# Budget: $896,000,000,000

set -e

echo "🚀 Starting Quantum Evolution Core Deployment"
echo "💰 Budget: \$896,000,000,000"
echo "⏰ Start time: $(date)"

# Configuration
CLUSTER_NAME="quantum-evolution-cluster"
NODE_COUNT=100
GPU_NODES=50
NAMESPACE="quantum-ai-evolution"

# Create Kubernetes cluster
echo "🔧 Creating Kubernetes cluster..."
gcloud container clusters create $CLUSTER_NAME \
    --num-nodes=$NODE_COUNT \
    --machine-type=n1-highmem-96 \
    --accelerator type=nvidia-tesla-a100,count=4 \
    --region=us-central1 \
    --node-locations=us-central1-a,us-central1-b,us-central1-c

# Deploy NVIDIA device plugin
echo "🔌 Deploying NVIDIA device plugin..."
kubectl apply -f https://raw.githubusercontent.com/GoogleCloudPlatform/container-engine-accelerators/master/nvidia-driver-installer/cos/daemonset-preloaded-latest.yaml

# Create namespace
echo "📁 Creating namespace..."
kubectl create namespace $NAMESPACE

# Deploy Redis cluster
echo "🗄️ Deploying Redis cluster..."
kubectl apply -f config/redis-cluster.yaml -n $NAMESPACE

# Deploy monitoring stack
echo "📊 Deploying monitoring..."
kubectl apply -f config/prometheus.yaml -n $NAMESPACE
kubectl apply -f config/grafana.yaml -n $NAMESPACE

# Build and push Docker image
echo "🐳 Building Docker image..."
docker build -t gcr.io/quantum-ai/evolution-core:latest .
docker push gcr.io/quantum-ai/evolution-core:latest

# Deploy main application
echo "🎯 Deploying Quantum Evolution Core..."
kubectl apply -f config/kubernetes.yaml -n $NAMESPACE

# Wait for deployment to be ready
echo "⏳ Waiting for deployment to be ready..."
kubectl wait --for=condition=available deployment/quantum-evolution-core -n $NAMESPACE --timeout=600s

# Deploy horizontal pod autoscaler
echo "📈 Deploying autoscaler..."
kubectl apply -f config/hpa.yaml -n $NAMESPACE

echo "✅ Deployment completed successfully!"
echo "🌐 Dashboard URL: http://$(kubectl get svc quantum-evolution-service -n $NAMESPACE -o jsonpath='{.status.loadBalancer.ingress[0].ip}')"

# Display cluster information
echo ""
echo "📊 Cluster Status:"
kubectl get nodes -o wide
kubectl get pods -n $NAMESPACE
