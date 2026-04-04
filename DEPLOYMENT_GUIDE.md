# Code Astra Sentry - Complete Deployment Guide

This guide covers the complete deployment of Code Astra Sentry with Docker, AWS EC2, and Jenkins CI/CD.

## 🐳 Phase 1: Dockerize Backend

### Step 1: Create Dockerfile (Already Done )
Location: `backend/Dockerfile`

```dockerfile
FROM python:3.10

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Step 2: Test Locally

1. Install Docker Desktop: https://www.docker.com/products/docker-desktop/

2. Build and run the Docker image:
```bash
cd backend
docker build -t codeastra-backend .
docker run -p 8000:8000 codeastra-backend
```

3. Verify the API:
   - Open: http://localhost:8000/docs
   - You should see FastAPI auto-generated documentation

##  Phase 2: AWS EC2 Setup

### Step 3: Launch EC2 Instance

1. Go to AWS Console → EC2 → Launch Instance
2. Configure:
   - **AMI**: Ubuntu 22.04 LTS
   - **Instance Type**: t2.micro (Free tier eligible)
   - **Security Groups**: Open ports:
     - 22 (SSH)
     - 8000 (Backend API)
     - 8080 (Jenkins)

### Step 4: Connect to EC2

```bash
ssh -i yourkey.pem ubuntu@YOUR_EC2_IP
```

### Step 5: Install Docker in EC2

```bash
sudo apt update
sudo apt install docker.io -y
sudo systemctl start docker
sudo systemctl enable docker
```

##  Phase 3: Push Docker Image to DockerHub

### Step 6: Login to DockerHub

On your local machine:
```bash
docker login
```

### Step 7: Tag & Push Image

```bash
docker tag codeastra-backend yourdockerhub/codeastra-backend
docker push yourdockerhub/codeastra-backend
```

##  Phase 4: Deploy Container on EC2

### Step 8: Pull and Run on EC2

On your EC2 instance:
```bash
sudo docker pull yourdockerhub/codeastra-backend
sudo docker run -d -p 8000:8000 yourdockerhub/codeastra-backend
```

### Step 9: Verify Deployment

Open: http://YOUR_EC2_IP:8000/docs

##  Phase 5: Setup Jenkins CI/CD

### Step 10: Install Jenkins on EC2

```bash
sudo apt install openjdk-17-jdk -y
sudo apt install jenkins -y
sudo systemctl start jenkins
```

### Step 11: Configure Jenkins

1. Open: http://YOUR_EC2_IP:8080
2. Get initial password:
   ```bash
   sudo cat /var/lib/jenkins/secrets/initialAdminPassword
   ```
3. Complete Jenkins setup wizard

### Step 12: Create Jenkins Pipeline

1. In Jenkins: New Item → Pipeline
2. Select "Pipeline script from SCM"
3. Add GitHub repo URL: https://github.com/Swathisr21/code-astra-sentry.git
4. Branch: main
5. Save

### Step 13: Configure Webhook (Optional)

1. In GitHub: Settings → Webhooks → Add webhook
2. Payload URL: http://YOUR_EC2_IP:8080/github-webhook/
3. Content type: application/json
4. Events: Just the push event

##  Phase 6: Automated CI/CD

### Jenkinsfile (Already Created )
Location: `Jenkinsfile`

The pipeline automatically:
- ✅ Pulls latest code from GitHub
- ✅ Builds Docker image
- ✅ Stops old container
- ✅ Deploys new container
- ✅ Application auto-updated

### Triggering Builds

1. **Manual**: In Jenkins → Build Now
2. **Automatic**: Push to GitHub (if webhook configured)

##  Final Verification

### Backend API
- URL: http://YOUR_EC2_IP:8000/docs
- Should show FastAPI documentation

### Jenkins Dashboard
- URL: http://YOUR_EC2_IP:8080
- Should show pipeline status

##  Commands Reference

### Local Development
```bash
# Start frontend
cd frontend && npm start

# Start backend
cd backend && python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Docker build and run
cd backend && docker build -t codeastra-backend . && docker run -p 8000:8000 codeastra-backend
```

### EC2 Commands
```bash
# Install Docker
sudo apt update && sudo apt install docker.io -y && sudo systemctl start docker

# Install Jenkins
sudo apt install openjdk-17-jdk jenkins -y && sudo systemctl start jenkins

# Deploy container
sudo docker pull yourdockerhub/codeastra-backend
sudo docker run -d -p 8000:8000 --name codeastra yourdockerhub/codeastra-backend

# View logs
sudo docker logs codeastra

# Stop and remove container
sudo docker stop codeastra && sudo docker rm codeastra
```

##  Troubleshooting

### Docker Issues
- Ensure Docker is running: `sudo systemctl status docker`
- Check container logs: `sudo docker logs container_name`

### Jenkins Issues
- Check Jenkins status: `sudo systemctl status jenkins`
- View Jenkins logs: `sudo tail -f /var/log/jenkins/jenkins.log`

### Network Issues
- Verify security groups allow traffic on ports 22, 8000, 8080
- Check EC2 instance is running and has public IP

##  Success!

Once completed, you'll have:
- ✅ Dockerized backend application
- ✅ AWS EC2 deployment
- ✅ Jenkins CI/CD pipeline
- ✅ Automated deployment on git push
- ✅ Live application accessible via EC2 IP

Your Code Astra Sentry application is now fully deployed with professional CI/CD!