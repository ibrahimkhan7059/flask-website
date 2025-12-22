#!/bin/bash

# EC2 Jenkins Dependencies Installation Script
# Run this on your EC2 instance where Jenkins is installed

echo "🚀 Installing Python, Docker, and other dependencies for Jenkins..."

# Update system
sudo yum update -y

# Install Python3 and pip
echo "📦 Installing Python3..."
sudo yum install python3 python3-pip -y

# Create symlink for python command
sudo ln -sf /usr/bin/python3 /usr/bin/python

# Install Docker
echo "🐳 Installing Docker..."
sudo yum install docker -y

# Start and enable Docker
sudo systemctl start docker
sudo systemctl enable docker

# Add jenkins user to docker group
echo "👤 Adding jenkins user to docker group..."
sudo usermod -aG docker jenkins

# Install Git (if not already installed)
echo "📝 Installing Git..."
sudo yum install git -y

# Install curl (if not already installed)
sudo yum install curl -y

# Install other useful tools
sudo yum install wget unzip -y

# Restart Jenkins to apply group changes
echo "🔄 Restarting Jenkins..."
sudo systemctl restart jenkins

# Verify installations
echo "✅ Verifying installations..."
echo "Python version:"
python3 --version
echo "Docker version:"
sudo docker --version
echo "Git version:"
git --version

# Test docker access for jenkins user
echo "🧪 Testing Docker access for jenkins user..."
sudo -u jenkins docker ps || echo "Note: Jenkins user will have docker access after next login"

echo "🎉 Installation complete!"
echo "🔔 Jenkins has been restarted. Please wait a moment before running your pipeline again."

# Display next steps
echo ""
echo "📋 Next Steps:"
echo "1. Wait 2-3 minutes for Jenkins to fully restart"
echo "2. Go to your Jenkins dashboard: http://56.228.31.59:8080/"
echo "3. Run your pipeline again"
echo "4. If issues persist, reboot the EC2 instance: sudo reboot"
