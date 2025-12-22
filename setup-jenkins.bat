@echo off
echo ========================================
echo Jenkins Setup for Flask Website
echo ========================================

echo.
echo Step 1: Starting Jenkins with Docker Compose...
docker-compose -f docker-compose.jenkins.yml up -d

echo.
echo Step 2: Waiting for Jenkins to start...
timeout /t 30

echo.
echo Step 3: Getting Jenkins initial admin password...
echo Please wait while Jenkins initializes...
timeout /t 60

docker exec jenkins-server cat /var/jenkins_home/secrets/initialAdminPassword > jenkins_password.txt
echo.
echo Jenkins initial admin password saved to jenkins_password.txt
echo.
type jenkins_password.txt

echo.
echo ========================================
echo Jenkins Setup Complete!
echo ========================================
echo.
echo 1. Open your browser and go to: http://localhost:8080
echo 2. Use the admin password shown above
echo 3. Install recommended plugins
echo 4. Create your first admin user
echo 5. Configure credentials for:
echo    - Docker Hub (docker-hub-credentials)
echo    - Kubernetes config (kubeconfig)
echo.
echo Next Steps:
echo 1. Create a new Pipeline job
echo 2. Use GitHub repository: https://github.com/ibrahimkhan7059/flask-website.git
echo 3. Set Script Path to: Jenkinsfile
echo.
echo ========================================

pause
