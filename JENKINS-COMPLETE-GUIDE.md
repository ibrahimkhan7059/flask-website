# Complete Jenkins CI/CD Setup Guide

## 🚀 Quick Start

### Option 1: Local Jenkins with Docker
```bash
# Start Jenkins server
docker-compose -f docker-compose.jenkins.yml up -d

# Get initial admin password
docker exec jenkins-server cat /var/jenkins_home/secrets/initialAdminPassword

# Access Jenkins at http://localhost:8080
```

### Option 2: Windows Quick Setup
```cmd
# Run the automated setup script
setup-jenkins.bat
```

## 📋 Prerequisites

### Required Software
- Docker Desktop
- Git
- Jenkins server (local or remote)
- Kubernetes cluster access

### Required Jenkins Plugins
1. **Pipeline**: Core pipeline functionality
2. **Docker Pipeline**: Docker build and push
3. **Kubernetes**: Deploy to Kubernetes clusters
4. **Git**: Source code management
5. **Blue Ocean**: Modern UI (optional)
6. **Slack Notification**: Team notifications (optional)

## 🔐 Jenkins Credentials Setup

### 1. Docker Hub Credentials
```
Credential ID: docker-hub-credentials
Type: Username with password
Username: [Your Docker Hub username]
Password: [Your Docker Hub password/token]
```

### 2. Kubernetes Config
```
Credential ID: kubeconfig
Type: Secret file
File: Upload your kubeconfig file from ~/.kube/config
```

### 3. GitHub Access Token (Optional)
```
Credential ID: github-token
Type: Secret text
Secret: [Your GitHub personal access token]
```

### 4. Slack Webhook (Optional)
```
Credential ID: slack-webhook
Type: Secret text
Secret: [Your Slack webhook URL]
```

## 🏗️ Pipeline Configuration

### Creating the Pipeline Job

1. **New Item** → **Pipeline**
2. **Pipeline** → **Pipeline script from SCM**
3. **SCM**: Git
4. **Repository URL**: `https://github.com/ibrahimkhan7059/flask-website.git`
5. **Branch**: `*/main`
6. **Script Path**: `Jenkinsfile`

### Environment Variables to Update

In `Jenkinsfile`, update these variables:
```groovy
environment {
    DOCKER_IMAGE = 'ibrahimkhan7059/flask-website'  // Your Docker Hub repo
    DOCKER_TAG = "${BUILD_NUMBER}"
    DOCKER_REGISTRY = 'registry.hub.docker.com'     // Your registry
    KUBECONFIG_CREDENTIAL_ID = 'kubeconfig'          // Your Jenkins credential
}
```

## 🔄 Pipeline Stages Explained

### 1. Checkout
- Downloads source code from GitHub
- Automatically triggered on code push

### 2. Install Dependencies
- Creates Python virtual environment
- Installs requirements from requirements.txt

### 3. Run Tests
- Executes pytest test suite
- Generates test reports

### 4. Code Quality Check
- Runs flake8 linting
- Checks code style and quality

### 5. Build Docker Image
- Builds Docker image from Dockerfile
- Tags with build number
- Pushes to Docker registry

### 6. Security Scan
- Scans Docker image for vulnerabilities
- Uses Trivy scanner

### 7. Deploy to Staging
- Deploys to staging Kubernetes namespace
- Updates deployment with new image

### 8. Health Check
- Verifies application is running
- Tests health endpoint
- Checks pod status

### 9. Deploy to Production
- Manual approval required
- Deploys to production namespace
- Only runs on main branch

## 🔧 Kubernetes Setup

### Create Namespaces
```bash
kubectl create namespace staging
kubectl create namespace production
```

### Configure RBAC (if needed)
```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: jenkins
  namespace: default
---
apiVersion: rbac.authorization.k8s.io/v1
kind: ClusterRoleBinding
metadata:
  name: jenkins
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: ClusterRole
  name: cluster-admin
subjects:
- kind: ServiceAccount
  name: jenkins
  namespace: default
```

## 📊 Monitoring and Notifications

### Health Check Endpoints
- **Health**: `GET /health` - Application health status
- **Metrics**: `GET /metrics` - Basic application metrics

### Slack Integration
```groovy
slackSend(
    channel: '#deployments',
    color: 'good',
    message: "✅ Flask Website deployed successfully! Build: ${BUILD_NUMBER}"
)
```

## 🐛 Troubleshooting

### Common Issues

#### 1. Docker Build Fails
```bash
# Check Docker daemon
docker version

# Verify Dockerfile syntax
docker build -t test .

# Check disk space
df -h
```

#### 2. Kubernetes Deployment Fails
```bash
# Check cluster connectivity
kubectl cluster-info

# Verify credentials
kubectl get nodes

# Check namespace
kubectl get namespaces
```

#### 3. Tests Fail
```bash
# Run tests locally
python -m pytest tests/ -v

# Check dependencies
pip install -r requirements.txt

# Verify Python environment
python --version
```

#### 4. Permission Issues
```bash
# Check Jenkins user permissions
id jenkins

# Verify Docker group membership
groups jenkins

# Check file permissions
ls -la /var/jenkins_home
```

### Debug Commands

#### Jenkins Logs
```bash
# Docker logs
docker logs jenkins-server -f

# System logs
sudo journalctl -u jenkins -f
```

#### Pipeline Debug
```groovy
// Add debug output
sh 'env | sort'
sh 'pwd && ls -la'
sh 'kubectl get pods --all-namespaces'
```

## 📈 Advanced Configuration

### Multi-branch Pipeline
1. Create **Multibranch Pipeline** job
2. Branch Sources → GitHub
3. Repository URL: `https://github.com/ibrahimkhan7059/flask-website.git`
4. Scan triggers → Periodically if not otherwise run

### Blue Ocean Setup
1. Install Blue Ocean plugin
2. Access via `http://localhost:8080/blue`
3. Modern pipeline visualization

### Webhook Configuration
```json
{
  "url": "http://your-jenkins-url/github-webhook/",
  "content_type": "application/json",
  "events": ["push", "pull_request"]
}
```

## 🔒 Security Best Practices

### Jenkins Security
1. **Enable CSRF Protection**
2. **Use Matrix-based Security**
3. **Regular Plugin Updates**
4. **Secure Jenkins URL with HTTPS**

### Credentials Management
1. **Use Jenkins Credential Store**
2. **Rotate Credentials Regularly**
3. **Limit Credential Scope**
4. **Use Service Accounts**

### Container Security
1. **Non-root User in Dockerfile** ✅
2. **Security Scanning with Trivy** ✅
3. **Minimal Base Images** ✅
4. **Regular Image Updates**

## 📝 Testing

### Run Tests Locally
```bash
# Install dependencies
pip install -r requirements.txt

# Run all tests
python -m pytest tests/ -v

# Run with coverage
python -m pytest tests/ --cov=app

# Run specific test
python -m pytest tests/test_app.py::test_health_check -v
```

### Test Docker Build
```bash
# Build image
docker build -t flask-website:test .

# Run container
docker run -p 5000:5000 flask-website:test

# Test health endpoint
curl http://localhost:5000/health
```

## 🚀 Deployment Strategies

### Rolling Update
```yaml
strategy:
  type: RollingUpdate
  rollingUpdate:
    maxUnavailable: 1
    maxSurge: 1
```

### Blue-Green Deployment
```bash
# Deploy to green environment
kubectl apply -f k8s/deployment.yaml -l version=green

# Switch traffic
kubectl patch service flask-service -p '{"spec":{"selector":{"version":"green"}}}'
```

### Canary Deployment
```yaml
# Deploy 10% traffic to new version
apiVersion: argoproj.io/v1alpha1
kind: Rollout
spec:
  strategy:
    canary:
      steps:
      - setWeight: 10
      - pause: {duration: 30s}
```

## 📋 Checklist

### Pre-deployment
- [ ] Jenkins server running
- [ ] Required plugins installed
- [ ] Credentials configured
- [ ] Kubernetes cluster accessible
- [ ] GitHub repository accessible

### Post-deployment
- [ ] Pipeline runs successfully
- [ ] Tests pass
- [ ] Application deployed
- [ ] Health checks pass
- [ ] Monitoring configured
- [ ] Team notifications working

## 🆘 Support

### Resources
- [Jenkins Documentation](https://www.jenkins.io/doc/)
- [Kubernetes Documentation](https://kubernetes.io/docs/)
- [Docker Documentation](https://docs.docker.com/)

### Contact
- GitHub Issues: Report bugs and feature requests
- Team Slack: #devops-support
- Email: support@yourcompany.com
