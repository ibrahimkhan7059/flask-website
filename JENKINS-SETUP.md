# Jenkins Setup Instructions for Flask Website

## Prerequisites
1. Jenkins server with the following plugins installed:
   - Docker Pipeline Plugin
   - Kubernetes Plugin
   - Pipeline Plugin
   - Git Plugin
   - Slack Notification Plugin (optional)

## Required Credentials in Jenkins
1. **Docker Hub Credentials** (`docker-hub-credentials`)
   - Kind: Username with password
   - Username: Your Docker Hub username
   - Password: Your Docker Hub password/token

2. **Kubernetes Config** (`kubeconfig`)
   - Kind: Secret file
   - File: Upload your kubeconfig file

3. **Slack Integration** (optional)
   - Kind: Secret text
   - Secret: Slack webhook URL

## Jenkins Pipeline Setup

### Method 1: Pipeline from SCM (Recommended)
1. Create a new Pipeline job in Jenkins
2. Under "Pipeline" section, select "Pipeline script from SCM"
3. SCM: Git
4. Repository URL: `https://github.com/ibrahimkhan7059/flask-website.git`
5. Branch: `*/main`
6. Script Path: `Jenkinsfile`

### Method 2: Direct Pipeline Script
1. Create a new Pipeline job in Jenkins
2. Under "Pipeline" section, select "Pipeline script"
3. Copy the content from `Jenkinsfile` into the script box

## Environment Variables to Configure

Update these in the Jenkinsfile environment section:
```groovy
environment {
    DOCKER_IMAGE = 'your-username/flask-website'
    DOCKER_REGISTRY = 'registry.hub.docker.com' // or your private registry
    KUBECONFIG_CREDENTIAL_ID = 'kubeconfig'
}
```

## Kubernetes Namespace Setup

Create production namespace:
```bash
kubectl create namespace production
kubectl create namespace staging
```

## Webhook Configuration (Optional)

To trigger builds automatically on GitHub push:
1. In your GitHub repository, go to Settings > Webhooks
2. Add webhook: `http://your-jenkins-url/github-webhook/`
3. Content type: `application/json`
4. Events: Push events

## Pipeline Stages Explanation

1. **Checkout**: Downloads code from GitHub
2. **Install Dependencies**: Sets up Python virtual environment
3. **Run Tests**: Executes unit tests (if available)
4. **Code Quality Check**: Runs flake8 linting
5. **Build Docker Image**: Creates and pushes Docker image
6. **Security Scan**: Scans Docker image for vulnerabilities
7. **Deploy to Staging**: Deploys to staging Kubernetes cluster
8. **Health Check**: Verifies application is running correctly
9. **Deploy to Production**: Manual approval for production deployment

## Monitoring and Notifications

- Pipeline status is sent to Slack (if configured)
- Build artifacts and logs are available in Jenkins
- Kubernetes deployment status is checked

## Troubleshooting

### Common Issues:
1. **Docker build fails**: Check Dockerfile and ensure Docker daemon is running
2. **Kubernetes deployment fails**: Verify kubeconfig and cluster connectivity
3. **Tests fail**: Check test dependencies and Python environment
4. **Permission denied**: Ensure Jenkins user has proper permissions

### Debug Commands:
```bash
# Check Jenkins logs
sudo journalctl -u jenkins -f

# Verify Docker
docker version

# Check Kubernetes connectivity
kubectl cluster-info

# Test Docker image locally
docker run -p 5000:5000 flask-website:latest
```

## Security Best Practices

1. Use Jenkins credentials store for sensitive data
2. Regularly update Docker base images
3. Run security scans on Docker images
4. Use non-root user in Docker containers (already configured)
5. Implement proper RBAC in Kubernetes
6. Regularly rotate credentials

## Next Steps

1. Configure all required credentials in Jenkins
2. Create the pipeline job
3. Run a test build
4. Set up monitoring and alerting
5. Configure automatic deployments for different branches
