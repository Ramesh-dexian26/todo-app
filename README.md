# Full-Stack Todo Application

A modern, full-stack todo application built with React 18 and FastAPI, containerized with Docker and ready for cloud deployment.

## Features

✨ **Frontend**
- React 18 with functional components and hooks
- Axios-based API client
- Beautiful, responsive UI with modern CSS styling
- Real-time todo management (add, update, delete, toggle)
- Error handling and loading states
- Todo statistics display

🚀 **Backend**
- FastAPI web framework with Python 3.11
- CORS enabled for cross-origin requests
- In-memory todo storage
- Full REST API with CRUD operations
- Auto-generated interactive API documentation at `/docs`
- Health check endpoint
- Type hints and request validation with Pydantic

🐳 **Docker & Deployment**
- Multi-stage Dockerfile for optimized frontend builds
- Lightweight Python 3.11 slim image for backend
- Docker Compose for local development with hot-reload
- Pre-configured for AWS ECS, Azure Container Instances, Google Cloud Run
- Network isolation between services
- Health checks for service reliability

## Project Structure

```
.
├── frontend/                 # React 18 application
│   ├── src/
│   │   ├── App.js           # Main todo component
│   │   ├── App.css          # Responsive styling
│   │   └── index.js         # React entry point
│   ├── public/
│   │   └── index.html       # HTML template
│   ├── package.json         # Dependencies and scripts
│   ├── Dockerfile           # Multi-stage build
│   └── .dockerignore        # Docker build exclusions
├── backend/                 # FastAPI application
│   ├── main.py             # API routes and logic
│   ├── requirements.txt     # Python dependencies
│   ├── Dockerfile          # Python 3.11 slim image
│   └── .dockerignore       # Docker build exclusions
├── docker-compose.yml      # Local development setup
└── README.md               # This file
```

## Prerequisites

- Docker and Docker Compose (for containerized deployment)
- OR Node.js 16+ and Python 3.11+ (for local development)

## Quick Start with Docker Compose

### 1. Clone/Download the project

```bash
cd path/to/project
```

### 2. Start the application

```bash
docker-compose up --build
```

This will:
- Build both frontend and backend images
- Start the backend service on port 8000
- Start the frontend service on port 3000
- Set up network communication between services
- Enable hot-reload for both services

### 3. Access the application

- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs (Swagger UI)
- **Alternative API Docs**: http://localhost:8000/redoc (ReDoc)

### 4. Stop the application

```bash
docker-compose down
```

## Local Development (Without Docker)

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the server
python -m uvicorn main:app --reload
```

Backend will be available at: http://localhost:8000

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

Frontend will be available at: http://localhost:3000

## API Endpoints

### Get All Todos
```http
GET /api/todos
```

**Response:**
```json
[
  {
    "id": 1,
    "title": "Sample todo",
    "completed": false
  }
]
```

### Get Specific Todo
```http
GET /api/todos/{todo_id}
```

### Create Todo
```http
POST /api/todos
Content-Type: application/json

{
  "title": "New todo",
  "completed": false
}
```

**Response:** Returns the created todo with assigned ID

### Update Todo
```http
PUT /api/todos/{todo_id}
Content-Type: application/json

{
  "title": "Updated title",
  "completed": true
}
```

### Delete Todo
```http
DELETE /api/todos/{todo_id}
```

**Response:**
```json
{
  "message": "Todo deleted successfully"
}
```

### Clear All Todos
```http
DELETE /api/todos
```

### Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "healthy"
}
```

## Environment Variables

### Frontend
- `REACT_APP_API_URL`: Backend API URL (default: `http://localhost:8000/api`)

### Backend
- `PYTHONUNBUFFERED`: Set to 1 (default in Docker)

## Docker Deployment

### Build Production Images

```bash
# Backend
docker build -t todo-backend:latest ./backend

# Frontend
docker build -t todo-frontend:latest ./frontend
```

### Run with Docker Compose

```bash
docker-compose up
```

### Push to Registry

```bash
# Tag images
docker tag todo-backend:latest your-registry/todo-backend:latest
docker tag todo-frontend:latest your-registry/todo-frontend:latest

# Push to registry (Docker Hub, ECR, ACR, etc.)
docker push your-registry/todo-backend:latest
docker push your-registry/todo-frontend:latest
```

## Cloud Deployment

### AWS ECS

1. Push images to Amazon ECR
2. Create ECS task definitions for frontend and backend
3. Create ECS services with load balancers
4. Configure service discovery for backend-frontend communication

### Azure Container Instances

1. Push images to Azure Container Registry
2. Deploy containers using Azure CLI or Azure Portal
3. Configure networking and environment variables

### Google Cloud Run

1. Push images to Google Container Registry
2. Deploy frontend and backend as separate Cloud Run services
3. Configure environment variables and service-to-service authentication

## Development Tips

- **Hot Reload**: Changes to code automatically reflect (frontend and backend)
- **API Documentation**: Visit http://localhost:8000/docs while backend is running
- **Network Issues**: Ensure ports 3000 and 8000 are not in use
- **Volume Mounts**: Node modules and Python packages are mounted as volumes for faster development

## Troubleshooting

### Frontend Can't Connect to Backend
- Ensure backend is running: `docker-compose logs backend`
- Check if API URL is correct in frontend environment
- Verify CORS is enabled in backend

### Port Already in Use
```bash
# Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# macOS/Linux
lsof -ti:3000 | xargs kill -9
```

### Docker Build Issues
```bash
# Clear build cache
docker-compose build --no-cache

# Check logs
docker-compose logs -f
```

## Technologies Used

**Frontend:**
- React 18
- Axios
- CSS3

**Backend:**
- FastAPI
- Uvicorn
- Pydantic

**Deployment:**
- Docker
- Docker Compose

## License

This project is open source and available under the MIT License.

## Contributing

Feel free to fork this project and submit pull requests for any improvements.

---

**Happy Coding! 🎉**
