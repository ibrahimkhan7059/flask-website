# EC2 Jenkins Setup Instructions

## Access Your Jenkins
URL: http://56.228.31.59:8080/

## Step-by-Step Pipeline Creation

### 1. Login to Jenkins
- Open browser and go to http://56.228.31.59:8080/
- Login with your credentials

### 2. Create New Pipeline Job
1. Click "New Item"
2. Enter item name: `flask-website-pipeline`
3. Select "Pipeline"
4. Click "OK"

### 3. Configure Pipeline
In the pipeline configuration:

**General Section:**
- Description: "Flask Website CI/CD Pipeline"
- ✅ Check "GitHub project"
- Project URL: `https://github.com/ibrahimkhan7059/flask-website/`

**Build Triggers:**
- ✅ Check "GitHub hook trigger for GITScm polling"

**Pipeline Section:**
- Definition: "Pipeline script from SCM"
- SCM: Git
- Repository URL: `https://github.com/ibrahimkhan7059/flask-website.git`
- Credentials: Add your GitHub credentials if private repo
- Branches to build: `*/main`
- Script Path: `Jenkinsfile`

### 4. Required Credentials Setup
Go to "Manage Jenkins" > "Manage Credentials" > "Global" > "Add Credentials"

#### A. Docker Hub Credentials
```
Kind: Username with password
ID: docker-hub-credentials
Username: ibrahimkhan7059
Password: [Your Docker Hub password/token]
Description: Docker Hub credentials
```

#### B. Kubernetes Config (if using K8s)
```
Kind: Secret file
ID: kubeconfig
File: Upload your kubeconfig file from EC2
Description: Kubernetes cluster config
```

### 5. Install Required Jenkins Plugins
Go to "Manage Jenkins" > "Manage Plugins" > "Available"

Search and install:
- Docker Pipeline
- Kubernetes CLI Plugin
- GitHub Integration Plugin
- Pipeline Plugin
- Blue Ocean (optional)

### 6. Build the Pipeline
1. Go to your pipeline job
2. Click "Build Now"
3. Check "Console Output" for progress

## EC2 Instance Requirements

Make sure your EC2 instance has:
1. Docker installed
2. Kubernetes CLI (if using K8s deployment)
3. Git installed
4. Sufficient disk space (at least 20GB)

## Security Group Settings
Ensure these ports are open in EC2 Security Group:
- 8080 (Jenkins)
- 22 (SSH)
- 80/443 (HTTP/HTTPS if needed)
- Your application ports

## Troubleshooting

### Common Issues:
1. **Permission Denied**: Add jenkins user to docker group
   ```bash
   sudo usermod -aG docker jenkins
   sudo systemctl restart jenkins
   ```

2. **Git not found**: Install git
   ```bash
   sudo yum install git -y  # Amazon Linux
   sudo apt-get install git -y  # Ubuntu
   ```

3. **Docker not found**: Install Docker
   ```bash
   sudo yum update -y
   sudo yum install docker -y
   sudo systemctl start docker
   sudo systemctl enable docker
   ```

### Check Logs:
```bash
# Jenkins logs
sudo journalctl -u jenkins -f

# Docker logs
sudo systemctl status docker

# Disk space
df -h
```

## Next Steps After Setup
1. Test the pipeline with a sample build
2. Configure webhook in GitHub for automatic triggers
3. Set up monitoring and notifications
4. Configure deployment to your target environment
