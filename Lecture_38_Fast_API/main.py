from fastapi import FastAPI
from fastapi import FastAPI, HTTPException

app = FastAPI(
    title="My FastAPI Application",
    version="1.0.0",
    description="This is a sample FastAPI application.",
    contact={
        "email": "john.doe@example.com"
    }
)

@app.get("/")
def root():
    return {"message": "Hello, World!"}

@app.get("/users/")
def get_users(limit: int, name: str):
    users = [
        {"id": 1, "name": "John Doe"},
        {"id": 2, "name": "Jane Smith"},
        {"id": 3, "name": "Alice Johnson"},
        {"id": 4, "name": "Bob Brown"},
        {"id": 5, "name": "Charlie Davis"},
        {"id": 6, "name": "David Evans"},
        {"id": 7, "name": "Eva Green"},
        {"id": 8, "name": "Frank Harris"},
        {"id": 9, "name": "Grace Lee"},
        {"id": 10, "name": "Henry Miller"}
        ]

    user_with_name = [user for user in users if user["name"]  == name]
    if not user_with_name:
        raise HTTPException(status_code=404, detail="User not found")        

    #return users[:limit]
    return user_with_name

@app.get("/users2/{user_id}")
def get_users2(user_id: int):
    users = [
        {"id": 1, "name": "John Doe"},
        {"id": 2, "name": "Jane Smith"},
        {"id": 3, "name": "Alice Johnson"},
        {"id": 4, "name": "Bob Brown"},
        {"id": 5, "name": "Charlie Davis"},
        {"id": 6, "name": "David Evans"},
        {"id": 7, "name": "Eva Green"},
        {"id": 8, "name": "Frank Harris"},
        {"id": 9, "name": "Grace Lee"},
        {"id": 10, "name": "Henry Miller"}
        ]

    user_with_id = [user for user in users if user["id"]  == user_id]
    if not user_with_id:
        raise HTTPException(status_code=404, detail="User not found")        

    return user_with_id


@app.post("/users")
def create_user():    
    return {"message": "User created successfully", "user": "user"}

@app.put("/users/{user_id}")
#def update_user(user_id: int, user: dict):
#    return {"message": f"User with ID {user_id} updated successfully", "user": user}
def update_user(user_id: int):
    return {"message": f"User with ID {user_id} updated successfully", "user": "user"}

@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    return {"message": f"User with ID {user_id} deleted successfully"}  