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
- Prometheus metrics collection for Jenkins monitoring
- Grafana dashboards for visualization and alerting

## Prometheus + Grafana Monitoring Setup

### Prerequisites for Monitoring
1. **Prometheus Plugin** for Jenkins
2. **Prometheus server** running on port 9090
3. **Grafana server** running on port 3000

### Install Prometheus Plugin in Jenkins
1. **Manage Jenkins** → **Plugins** → **Available Plugins**
2. Search and install: **Prometheus metrics plugin**
3. **Restart Jenkins** after installation

### Configure Prometheus Plugin
1. **Manage Jenkins** → **System Configuration**
2. Find **Prometheus** section
3. Enable the following options:
   - ✅ Collect metrics for builds
   - ✅ Count successful builds  
   - ✅ Count failed builds
   - ✅ Collect disk usage metrics
4. **Path**: `/prometheus` (default endpoint)
5. **Save Configuration**

### Prometheus Configuration (prometheus.yml)
```yaml
global:
  scrape_interval: 15s
  evaluation_interval: 15s

rule_files:
  - "jenkins_rules.yml"

scrape_configs:
  # Prometheus self-monitoring
  - job_name: 'prometheus'
    static_configs:
      - targets: ['localhost:9090']

  # Jenkins metrics collection
  - job_name: 'jenkins'
    static_configs:
      - targets: ['56.228.31.59:8080']  # Your actual Jenkins IP
    metrics_path: '/prometheus'
    scrape_interval: 30s
    scrape_timeout: 10s

  # Flask application uptime monitoring
  - job_name: 'flask-app'
    static_configs:
      - targets: ['56.228.31.59:5000']     # Your Flask app IP
    metrics_path: '/'                      # Monitor homepage instead of /metrics
    scrape_interval: 30s
    scrape_timeout: 10s

  # System metrics (if node_exporter is installed)
  - job_name: 'node-exporter'
    static_configs:
      - targets: ['56.228.31.59:9100'] # Your server IP (install node_exporter if needed)

  # Grafana self-monitoring
  - job_name: 'grafana'
    static_configs:
      - targets: ['56.228.31.59:3000'] # Your actual Grafana IP
    metrics_path: '/api/health'
    scrape_interval: 60s

# Alerting rules
alerting:
  alertmanagers:
    - static_configs:
        - targets:
          - alertmanager:9093
```

### Jenkins Alert Rules (jenkins_rules.yml)
```yaml
groups:
  - name: jenkins.rules
    rules:
      # Alert when Jenkins builds are failing frequently
      - alert: JenkinsHighFailureRate
        expr: (increase(default_jenkins_builds_failed_builds_total[1h]) / increase(default_jenkins_builds_total_builds_total[1h])) > 0.5
        for: 10m
        labels:
          severity: warning
        annotations:
          summary: "High Jenkins build failure rate"
          description: "Jenkins build failure rate is above 50% for the last hour"

      # Alert when Jenkins executor queue is growing
      - alert: JenkinsQueueHigh
        expr: default_jenkins_executors_queue_length > 5
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Jenkins build queue is growing"
          description: "Jenkins has {{ $value }} builds waiting in queue"

      # Alert when Jenkins is down
      - alert: JenkinsDown
        expr: up{job="jenkins"} == 0
        for: 2m
        labels:
          severity: critical
        annotations:
          summary: "Jenkins server is down"
          description: "Jenkins server has been down for more than 2 minutes"

      # Alert when Jenkins memory usage is high
      - alert: JenkinsHighMemoryUsage
        expr: (vm_memory_total_used_window_1h{quantile="0.95"} / vm_memory_total_committed_window_1h{quantile="0.95"}) > 0.9
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Jenkins high memory usage"
          description: "Jenkins memory usage is above 90%"
```

### Key Jenkins Metrics to Monitor
```promql
# Executor Status
default_jenkins_executors_available        # Available executors
default_jenkins_executors_busy             # Busy executors  
default_jenkins_executors_idle             # Idle executors
default_jenkins_executors_queue_length     # Build queue length

# Build Metrics
default_jenkins_builds_total               # Total builds
default_jenkins_builds_success_total       # Successful builds
default_jenkins_builds_failed_total        # Failed builds
jenkins_builds_duration_milliseconds       # Build duration

# Memory Metrics
vm_memory_total_used_window_1h             # Memory usage over 1 hour
vm_memory_pools_Metaspace_used_window_1h   # Metaspace memory usage
vm_gc_G1_Young_Generation_time             # Garbage collection metrics

# Queue Metrics
jenkins_queue_blocked_history              # Queue blocking time
jenkins_queue_waiting_item_count           # Items waiting in queue
```

### Grafana Dashboard Setup
1. **Add Prometheus Data Source**:
   - URL: `http://prometheus:9090` (if running in Docker)
   - Or: `http://YOUR_PROMETHEUS_IP:9090`

2. **Import Jenkins Dashboard**:
   - Dashboard ID: `9964` (Jenkins Performance and Health Overview)
   - Or create custom dashboard with these panels:

### Custom Grafana Panels
```json
{
  "panels": [
    {
      "title": "Jenkins Executor Status",
      "type": "stat",
      "targets": [
        {
          "expr": "default_jenkins_executors_available",
          "legendFormat": "Available Executors"
        },
        {
          "expr": "default_jenkins_executors_busy",
          "legendFormat": "Busy Executors"
        }
      ]
    },
    {
      "title": "Build Success Rate",
      "type": "gauge", 
      "targets": [
        {
          "expr": "(default_jenkins_builds_success_total / default_jenkins_builds_total) * 100",
          "legendFormat": "Success Rate %"
        }
      ]
    },
    {
      "title": "Memory Usage Trend",
      "type": "timeseries",
      "targets": [
        {
          "expr": "vm_memory_total_used_window_1h{quantile=\"0.95\"} / 1024 / 1024",
          "legendFormat": "Memory Used (MB)"
        }
      ]
    }
  ]
}
```

### Monitoring Setup Commands
```bash
# Update Prometheus configuration
sudo docker cp prometheus.yml prometheus:/etc/prometheus/prometheus.yml

# Restart Prometheus to apply new config  
sudo docker restart prometheus

# Verify Jenkins metrics endpoint
curl http://YOUR_JENKINS_IP:8080/prometheus

# Check Prometheus targets
curl http://YOUR_PROMETHEUS_IP:9090/api/v1/targets

# Test Grafana connectivity
curl http://YOUR_GRAFANA_IP:3000/api/health
```

### Docker Compose for Complete Monitoring Stack
```yaml
version: '3.8'
services:
  prometheus:
    image: prom/prometheus:latest
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
      - ./jenkins_rules.yml:/etc/prometheus/jenkins_rules.yml
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.path=/prometheus'
      - '--web.console.libraries=/etc/prometheus/console_libraries'
      - '--web.console.templates=/etc/prometheus/consoles'
      - '--web.enable-lifecycle'

  grafana:
    image: grafana/grafana:latest
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=admin
    volumes:
      - grafana-storage:/var/lib/grafana

volumes:
  grafana-storage:
```

## Troubleshooting

### Common Issues:
1. **Docker build fails**: Check Dockerfile and ensure Docker daemon is running
2. **Kubernetes deployment fails**: Verify kubeconfig and cluster connectivity
3. **Tests fail**: Check test dependencies and Python environment
4. **Permission denied**: Ensure Jenkins user has proper permissions

### Prometheus Monitoring Issues:
1. **Jenkins metrics not appearing in Prometheus**:
   - Verify Prometheus plugin is installed and enabled
   - Check Jenkins metrics endpoint: `curl http://JENKINS_IP:8080/prometheus`
   - Ensure Prometheus can reach Jenkins (network/firewall)

2. **Grafana cannot connect to Prometheus**:
   - Verify Prometheus is running: `curl http://PROMETHEUS_IP:9090/-/healthy`
   - Check data source URL in Grafana settings
   - Test connectivity from Grafana container: `docker exec grafana curl prometheus:9090`

3. **Missing Jenkins metrics**:
   - Restart Jenkins after installing Prometheus plugin
   - Check Jenkins logs: `docker logs jenkins` or `sudo journalctl -u jenkins -f`
   - Verify plugin configuration in Jenkins System settings

4. **Alerts not firing**:
   - Check alert rules syntax: `promtool check rules jenkins_rules.yml`
   - Verify Alertmanager configuration
   - Check Prometheus rules page: `http://PROMETHEUS_IP:9090/rules`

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

# Prometheus monitoring debug
curl http://JENKINS_IP:8080/prometheus | head -20
curl http://PROMETHEUS_IP:9090/api/v1/targets | jq '.data.activeTargets[].health'
docker logs prometheus
docker logs grafana

# Test Jenkins metrics endpoint
curl -s http://JENKINS_IP:8080/prometheus | grep "default_jenkins_executors"

# Check Prometheus configuration
docker exec prometheus cat /etc/prometheus/prometheus.yml

# Validate Prometheus config
docker exec prometheus promtool check config /etc/prometheus/prometheus.yml
```

### Performance Optimization:
1. **Prometheus Storage**: Configure retention and storage limits
2. **Scrape Intervals**: Adjust based on your monitoring needs
3. **Grafana Queries**: Optimize PromQL queries for better performance
4. **Jenkins Heap**: Increase Java heap size if monitoring shows high memory usage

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
