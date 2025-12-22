# Quick Commands for EC2 Jenkins Setup

## 1. Access Your Jenkins
```
URL: http://56.228.31.59:8080/
```

## 2. SSH to EC2 Instance (if needed)
```bash
ssh -i your-key.pem ec2-user@56.228.31.59
```

## 3. Check Jenkins Status on EC2
```bash
sudo systemctl status jenkins
sudo journalctl -u jenkins -f
```

## 4. Install Docker on EC2 (if not installed)
```bash
sudo yum update -y
sudo yum install docker -y
sudo systemctl start docker
sudo systemctl enable docker
sudo usermod -aG docker jenkins
sudo systemctl restart jenkins
```

## 5. Install Required Tools
```bash
# Install Git
sudo yum install git -y

# Install Python3 and pip
sudo yum install python3 python3-pip -y

# Install kubectl (if using Kubernetes)
curl -o kubectl https://amazon-eks.s3.us-west-2.amazonaws.com/1.21.2/2021-07-05/bin/linux/amd64/kubectl
chmod +x ./kubectl
sudo mv ./kubectl /usr/local/bin
```

## 6. Jenkins Pipeline Creation Commands

### Create Pipeline via Jenkins CLI (optional)
```bash
# Download Jenkins CLI
wget http://56.228.31.59:8080/jnlpJars/jenkins-cli.jar

# Create pipeline job
java -jar jenkins-cli.jar -s http://56.228.31.59:8080/ create-job flask-website-pipeline < pipeline-config.xml
```

## 7. Verify Setup
```bash
# Check Docker
docker --version
docker ps

# Check Git
git --version

# Check Python
python3 --version
pip3 --version

# Check Jenkins
curl http://56.228.31.59:8080/
```

## 8. Troubleshooting Commands
```bash
# Jenkins logs
sudo tail -f /var/log/jenkins/jenkins.log

# Docker logs
sudo journalctl -u docker.service

# Disk space check
df -h

# Memory usage
free -m

# Process check
ps aux | grep jenkins
```

## 9. Security Group Requirements
Make sure these ports are open:
- **8080**: Jenkins Web UI
- **22**: SSH access
- **5000**: Flask application (if running directly)
- **80/443**: HTTP/HTTPS (if using reverse proxy)

## 10. GitHub Webhook Setup
1. Go to your GitHub repository: https://github.com/ibrahimkhan7059/flask-website
2. Settings → Webhooks → Add webhook
3. Payload URL: `http://56.228.31.59:8080/github-webhook/`
4. Content type: `application/json`
5. Events: `Push events`
