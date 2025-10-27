.PHONY: help install test run docker-build docker-up docker-down clean lint format

help:
	@echo "DataConverter - Part of LabKit Tech Stack"
	@echo ""
	@echo "Available commands:"
	@echo "  make install       Install dependencies"
	@echo "  make test         Run test suite"
	@echo "  make run          Run development server"
	@echo "  make docker-build Build Docker image"
	@echo "  make docker-up    Start Docker containers"
	@echo "  make docker-down  Stop Docker containers"
	@echo "  make clean        Clean temporary files"
	@echo "  make lint         Run linting checks"
	@echo "  make format       Format code"

install:
	pip install -r requirements.txt

test:
	pytest

test-coverage:
	pytest --cov=src --cov-report=html --cov-report=term

run:
	uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

docker-build:
	docker-compose build

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

docker-logs:
	docker-compose logs -f

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -type d -name "htmlcov" -exec rm -rf {} +
	find . -type f -name ".coverage" -delete

lint:
	@echo "Checking code style..."
	@python -m flake8 src tests --max-line-length=100 --ignore=E501,W503 || true

format:
	@echo "Formatting code..."
	@python -m black src tests --line-length=100 || true
	@python -m isort src tests || true

dev-setup: install
	@echo "Development environment ready!"
	@echo "Run 'make run' to start the server"
