# Emergency Fix Commands for EC2 Jenkins

## 🚨 Quick Fix: Run these commands on your EC2 instance

### SSH to EC2:
```bash
ssh -i your-key.pem ec2-user@56.228.31.59
```

### Install Python3:
```bash
sudo yum update -y
sudo yum install python3 python3-pip -y
sudo ln -sf /usr/bin/python3 /usr/bin/python
```

### Install Docker:
```bash
sudo yum install docker -y
sudo systemctl start docker
sudo systemctl enable docker
sudo usermod -aG docker jenkins
```

### Install Git and Curl:
```bash
sudo yum install git curl wget -y
```

### Restart Jenkins:
```bash
sudo systemctl restart jenkins
```

### Verify Everything:
```bash
# Check installations
python3 --version
docker --version
git --version

# Check Jenkins status
sudo systemctl status jenkins

# Test docker for jenkins user
sudo -u jenkins docker ps
```

## 🔄 Alternative: Reboot EC2 Instance
If the above doesn't work:
```bash
sudo reboot
```

## 🧪 Test Pipeline After Fix
1. Wait 2-3 minutes after restart
2. Go to: http://56.228.31.59:8080/
3. Run your pipeline: `flask-website-pipeline`

## 📋 Pipeline Status Check
After running the commands above, your pipeline should pass these stages:
- ✅ Checkout
- ✅ Install Dependencies  
- ✅ Run Tests
- ✅ Build Docker Image
- ✅ Deploy

## 🆘 If Still Failing
Check Jenkins logs:
```bash
sudo journalctl -u jenkins -f
sudo tail -f /var/log/jenkins/jenkins.log
```

Check Docker permissions:
```bash
sudo getent group docker
sudo usermod -aG docker jenkins
sudo systemctl restart jenkins
```
