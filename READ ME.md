# Task 5 - Deployment and Production
Production deployment for Task Manager API.

Environments: Dev -> Staging -> Production
Staging URL: http://staging-IP:5000
Production URL: http://<EC2-IP>

Deploy: ./deploy.sh
Rollback: docker-compose -f docker-compose.prod.yml down && docker run -d task5-app:previous

Monitoring: docker logs, CloudWatch, health endpoint
Backup: Daily Postgres dump to S3
