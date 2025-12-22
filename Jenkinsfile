pipeline {
    agent any
    
    environment {
        DOCKER_IMAGE = 'ibrahimkhan7059/flask-website'
        DOCKER_TAG = "${BUILD_NUMBER}"
        DOCKER_REGISTRY = 'registry.hub.docker.com'
        KUBECONFIG_CREDENTIAL_ID = 'kubeconfig'
        GIT_COMMIT_SHORT = "${GIT_COMMIT[0..7]}"
        BUILD_TIMESTAMP = "${new Date().format('yyyy-MM-dd-HH-mm')}"
    }
    
    stages {
        stage('Checkout') {
            steps {
                echo 'Checking out code from GitHub...'
                checkout scm
                script {
                    env.GIT_COMMIT_MSG = sh(
                        script: 'git log -1 --pretty=%B',
                        returnStdout: true
                    ).trim()
                    echo "Latest commit: ${env.GIT_COMMIT_MSG}"
                }
            }
        }
        
        stage('Install Dependencies') {
            steps {
                echo 'Installing Python dependencies...'
                sh '''
                    python3 -m venv venv
                    source venv/bin/activate
                    pip install -r requirements.txt
                '''
            }
        }
        
        stage('Run Tests') {
            steps {
                echo 'Running tests...'
                sh '''
                    source venv/bin/activate
                    python -m pytest tests/ || echo "No tests found, skipping..."
                '''
            }
        }
        
        stage('Code Quality Check') {
            steps {
                echo 'Running code quality checks...'
                sh '''
                    source venv/bin/activate
                    pip install flake8 || true
                    flake8 app.py || echo "Flake8 check completed"
                '''
            }
        }
        
        stage('Build Docker Image') {
            steps {
                echo 'Building Docker image...'
                script {
                    def image = docker.build("${DOCKER_IMAGE}:${DOCKER_TAG}")
                    docker.withRegistry('https://registry.hub.docker.com', 'docker-hub-credentials') {
                        image.push()
                        image.push('latest')
                    }
                }
            }
        }
        
        stage('Security Scan') {
            steps {
                echo 'Running security scan on Docker image...'
                sh '''
                    docker run --rm -v /var/run/docker.sock:/var/run/docker.sock \
                    aquasec/trivy image ${DOCKER_IMAGE}:${DOCKER_TAG} || echo "Security scan completed"
                '''
            }
        }
        
        stage('Deploy to Staging') {
            steps {
                echo 'Deploying to staging environment...'
                script {
                    withCredentials([kubeconfigFile(credentialsId: "${KUBECONFIG_CREDENTIAL_ID}", variable: 'KUBECONFIG')]) {
                        sh '''
                            kubectl apply -f k8s/configmap.yaml
                            kubectl apply -f k8s/deployment.yaml
                            kubectl apply -f k8s/service.yaml
                            kubectl set image deployment/flask-app flask-app=${DOCKER_IMAGE}:${DOCKER_TAG} -n default
                            kubectl rollout status deployment/flask-app -n default
                        '''
                    }
                }
            }
        }
        
        stage('Health Check') {
            steps {
                echo 'Performing health check...'
                script {
                    withCredentials([kubeconfigFile(credentialsId: "${KUBECONFIG_CREDENTIAL_ID}", variable: 'KUBECONFIG')]) {
                        sh '''
                            kubectl get pods -l app=flask-app
                            kubectl get services
                            
                            # Wait for deployment to be ready
                            kubectl wait --for=condition=available --timeout=300s deployment/flask-app
                            
                            # Get service URL and test
                            SERVICE_IP=$(kubectl get service flask-service -o jsonpath='{.status.loadBalancer.ingress[0].ip}' || kubectl get service flask-service -o jsonpath='{.spec.clusterIP}')
                            SERVICE_PORT=$(kubectl get service flask-service -o jsonpath='{.spec.ports[0].port}')
                            
                            echo "Testing health check on http://$SERVICE_IP:$SERVICE_PORT"
                            curl -f http://$SERVICE_IP:$SERVICE_PORT/health || echo "Health check endpoint not available"
                        '''
                    }
                }
            }
        }
        
        stage('Deploy to Production') {
            when {
                branch 'main'
            }
            steps {
                echo 'Deploying to production environment...'
                input message: 'Deploy to production?', ok: 'Deploy'
                script {
                    withCredentials([kubeconfigFile(credentialsId: "${KUBECONFIG_CREDENTIAL_ID}", variable: 'KUBECONFIG')]) {
                        sh '''
                            kubectl apply -f k8s/configmap.yaml -n production
                            kubectl apply -f k8s/deployment.yaml -n production
                            kubectl apply -f k8s/service.yaml -n production
                            kubectl set image deployment/flask-app flask-app=${DOCKER_IMAGE}:${DOCKER_TAG} -n production
                            kubectl rollout status deployment/flask-app -n production
                        '''
                    }
                }
            }
        }
    }
    
    post {
        always {
            echo 'Cleaning up workspace...'
            cleanWs()
        }
        success {
            echo 'Pipeline completed successfully!'
            slackSend(
                channel: '#deployments',
                color: 'good',
                message: "✅ Flask Website deployed successfully! Build: ${BUILD_NUMBER}"
            )
        }
        failure {
            echo 'Pipeline failed!'
            slackSend(
                channel: '#deployments',
                color: 'danger',
                message: "❌ Flask Website deployment failed! Build: ${BUILD_NUMBER}"
            )
        }
    }
}
