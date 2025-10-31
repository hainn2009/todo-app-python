Build todo app with python

### Start
venv\Scripts\activate
uvicorn main:app --reload

### Convert to microservice
uvicorn todo-service.main:app --host 0.0.0.0 --port 8001 --reload