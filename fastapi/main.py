from fastapi import FastAPI

app = FastAPI(
    title="FastAPI Docker API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Chanvirak"
    }

@app.get("/users")
def get_users():
    return [
        {"id": 1, "name": "Kay Chanvireak"},
        {"id": 2, "name": "Student"}
    ]