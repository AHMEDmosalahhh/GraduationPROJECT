
#!/bin/bash

# PhishIt Deployment Script
echo "Starting PhishIt Deployment..."

# Check if .env file exists
if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "Please edit .env file with your configuration"
    exit 1
fi

# Build and start services
echo "Building Docker containers..."
docker-compose build

echo "Starting services..."
docker-compose up -d

echo "Waiting for services to start..."
sleep 10

echo "Running database migrations..."
docker-compose exec web python -c "
from app import app, db
with app.app_context():
    db.create_all()
    print('Database tables created')
"

echo "PhishIt is now live!"
echo "Access your site at: https://yourdomain.com"
echo "Check logs with: docker-compose logs -f"
