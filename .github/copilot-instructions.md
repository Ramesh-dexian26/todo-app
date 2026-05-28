<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

# Full-Stack Todo Application - Development Guide

## Project Overview

This is a full-stack todo application with React 18 frontend and FastAPI backend, containerized with Docker.

**Tech Stack:**
- Frontend: React 18, Axios, CSS3
- Backend: FastAPI, Python 3.11, Uvicorn
- Deployment: Docker, Docker Compose
- Ports: Frontend (3000), Backend (8000)

## Quick Start

### With Docker Compose (Recommended)
```bash
docker-compose up --build
```
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs

### Local Development
```bash
# Terminal 1: Backend
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
python -m uvicorn main:app --reload

# Terminal 2: Frontend
cd frontend
npm install
npm start
```

## Directory Structure

```
.
├── frontend/          # React application (port 3000)
│   ├── src/
│   │   ├── App.js     # Main todo component with CRUD operations
│   │   ├── App.css    # Responsive styling
│   │   └── index.js   # React entry point
│   ├── public/        # Static assets
│   ├── Dockerfile     # Multi-stage build
│   └── package.json   # Dependencies
├── backend/           # FastAPI application (port 8000)
│   ├── main.py        # API routes and in-memory storage
│   ├── requirements.txt
│   └── Dockerfile     # Python 3.11 slim image
├── docker-compose.yml # Local development orchestration
└── README.md          # Full documentation
```

## API Endpoints

| Method | Endpoint | Purpose |
|--------|----------|---------|
| GET | `/api/todos` | Fetch all todos |
| GET | `/api/todos/{id}` | Fetch specific todo |
| POST | `/api/todos` | Create new todo |
| PUT | `/api/todos/{id}` | Update todo |
| DELETE | `/api/todos/{id}` | Delete todo |
| DELETE | `/api/todos` | Clear all todos |
| GET | `/health` | Health check |
| GET | `/docs` | Interactive API documentation (Swagger) |

## Development Workflow

### Frontend Development
- Component: [App.js](frontend/src/App.js) - Main component with todo state management
- Styling: [App.css](frontend/src/App.css) - Responsive design with gradients
- API calls use Axios with base URL: `http://localhost:8000/api`

### Backend Development
- Main file: [main.py](backend/main.py)
- In-memory storage: Python dictionary `todos_db`
- CORS enabled for all origins (development only)
- Auto-generates API docs with FastAPI

### Key Features
- ✅ Add, edit, delete, and toggle todos
- ✅ Real-time state management on frontend
- ✅ Error handling and loading states
- ✅ Responsive UI with modern CSS
- ✅ Hot-reload enabled in Docker Compose
- ✅ Health checks for service reliability

## Important Notes

1. **CORS**: Backend allows all origins for development. Restrict in production.
2. **Storage**: In-memory only. Data resets on backend restart.
3. **Hot Reload**: Both services support auto-reload during development
4. **API Base URL**: Frontend expects backend at `http://localhost:8000/api`
5. **Docker Networking**: Services communicate via `todo-network` bridge

## Debugging

### Check Logs
```bash
docker-compose logs backend
docker-compose logs frontend
```

### Test API
```bash
# Get all todos
curl http://localhost:8000/api/todos

# Create todo
curl -X POST http://localhost:8000/api/todos \
  -H "Content-Type: application/json" \
  -d '{"title":"Test","completed":false}'
```

### Common Issues
- **Port conflicts**: Change ports in `docker-compose.yml`
- **CORS errors**: Ensure backend CORS middleware is configured
- **Build failures**: Run `docker-compose build --no-cache`

## Production Deployment

1. Update `docker-compose.yml` for production environment
2. Use `docker build` with proper tagging strategy
3. Push to container registry (ECR, ACR, GCR)
4. Deploy to AWS ECS, Azure Container Instances, or Google Cloud Run
5. Configure environment variables for your cloud platform
6. Set up proper CORS policies for production domain

## Extending the Application

### Add Database
Replace in-memory `todos_db` with SQLAlchemy + PostgreSQL

### Add Authentication
Use FastAPI security utilities (OAuth2, JWT)

### Add Testing
- Frontend: Jest + React Testing Library
- Backend: pytest

### Add Task Categories/Tags
Extend Todo model with additional fields

---

**For full documentation, see [README.md](README.md)**
