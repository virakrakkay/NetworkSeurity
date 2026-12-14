from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(
    title="NA System API",
    description="Simple FastAPI service running in Docker with GET and POST endpoints.",
    version="1.0.0",
)


class UserCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    role: str = Field(default="student", max_length=100)


class User(BaseModel):
    id: int
    name: str
    role: str


users: list[User] = [
    User(id=1, name="Chanvireak", role="admin"),
    User(id=2, name="Neou", role="student"),
]


@app.get("/")
def root():
    return {"message": "Chanvireak"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/users", response_model=list[User])
def get_users():
    return users


@app.get("/users/{user_id}", response_model=User)
def get_user(user_id: int):
    for user in users:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")


@app.post("/users", response_model=User, status_code=status.HTTP_201_CREATED)
def create_user(payload: UserCreate):
    new_id = max((user.id for user in users), default=0) + 1
    user = User(id=new_id, name=payload.name, role=payload.role)
    users.append(user)
    return user


@app.post("/message")
def create_message(payload: dict):
    return {"message": payload.get("message", "Chanvireak")}
