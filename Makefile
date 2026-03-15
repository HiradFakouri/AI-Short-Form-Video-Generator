.PHONY: help setup dev stop reset seed test test-backend test-frontend logs

help: ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-20s\033[0m %s\n", $$1, $$2}'

# ── Local development (no Docker) ─────────────────────────────────────────────

setup: ## First-time local setup
	@echo "Setting up backend..."
	cd backend && python -m venv venv && . venv/bin/activate && pip install -r requirements.txt
	@echo "Copying .env files..."
	cp -n backend/.env.example backend/.env || true
	cp -n frontend/.env.example frontend/.env.local || true
	@echo "Setting up frontend..."
	cd frontend && npm install --legacy-peer-deps
	@echo "\n✅ Setup complete! Run 'make dev' to start."

dev-backend: ## Start backend only
	cd backend && uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

dev-frontend: ## Start frontend only
	cd frontend && npm run dev

dev: ## Start backend + frontend in parallel
	@echo "Starting backend and frontend..."
	@(cd backend && uvicorn app.main:app --reload --port 8000) & \
	 (cd frontend && npm run dev) & \
	wait

seed: ## Seed demo data into database
	cd backend && python seed.py

# ── Docker ─────────────────────────────────────────────────────────────────────

docker-up: ## Start all services with Docker
	cd infra && docker-compose up -d --build

docker-stop: ## Stop Docker services
	cd infra && docker-compose stop

docker-down: ## Tear down Docker services and volumes
	cd infra && docker-compose down -v

docker-logs: ## Tail Docker logs
	cd infra && docker-compose logs -f

docker-seed: ## Seed data in Docker
	docker exec aivideo_backend python seed.py

# ── Database ───────────────────────────────────────────────────────────────────

db-migrate: ## Run Alembic migrations
	cd backend && alembic upgrade head

db-revision: ## Create a new migration
	cd backend && alembic revision --autogenerate -m "$(msg)"

db-reset: ## Drop and recreate DB tables (dev only)
	cd backend && python -c "from app.core.database import engine, Base; import app.models; Base.metadata.drop_all(bind=engine); Base.metadata.create_all(bind=engine); print('DB reset!')"

# ── Testing ────────────────────────────────────────────────────────────────────

test-backend: ## Run backend tests
	cd backend && pytest -v --tb=short

test-frontend: ## Run frontend tests
	cd frontend && npm test

test: test-backend test-frontend ## Run all tests

# ── Utils ──────────────────────────────────────────────────────────────────────

clean: ## Remove temp files
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -name "*.pyc" -delete 2>/dev/null || true
	rm -f backend/test.db
