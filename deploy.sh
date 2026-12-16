#!/bin/bash
# Deploy to Production - Staging -> Production
echo "1. Pull latest code"
git pull origin main
echo "2. Run tests"
pytest -v
echo "3. Build image"
docker build -t task5-app:latest .
echo "4. Stop old container"
docker-compose -f docker-compose.prod.yml down
echo "5. Start production"
docker-compose -f docker-compose.prod.yml up -d
echo "6. Health check"
sleep 5
curl -f http://localhost:5000/health
echo "Deploy successful!"
