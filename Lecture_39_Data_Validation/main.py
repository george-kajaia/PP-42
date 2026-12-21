from fastapi import FastAPI
from fastapi import FastAPI, HTTPException, Request
from typing import Any
from schema import UserCreateRequest, UserRole, UserPermissionRequest, UserCreateResponse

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
async def get_users(limit: int, name: str):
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
async def get_users2(user_id: int):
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

#------------------------------------------------------------------------------------------------------

@app.post("/users")
async def create_user(data: dict):
    print(data)
    return {"message": "User created successfully", "user": "user"}


@app.post("/users-any")
async def create_user_any(data: Any):
    print(data)
    return {"message": "User created successfully", "user": "user"}


@app.post("/users-request")
async def create_user_request(data: Request):
    json_data = await data.json()

    if 'name' not in json_data.keys():
        return {"message": "Name is required"}

    print(json_data)
    return {"message": "User created successfully", "user": "user"}



@app.post("/users-pydantic", response_model=UserCreateResponse)
async def create_user_pydantic(data: UserCreateRequest):    
    print(data)
    return UserCreateResponse(**data.dict())

#------------------------------------------------------------------------------------------------------

@app.get("/rols")
async def get_user_rols():    
    return UserRole.__members__


@app.post("/persmissions")
async def get_user_permissions(data: UserPermissionRequest):    
    return data
#------------------------------------------------------------------------------------------------------

@app.put("/users/{user_id}")
#def update_user(user_id: int, user: dict):
#    return {"message": f"User with ID {user_id} updated successfully", "user": user}
async def update_user(user_id: int):
    return {"message": f"User with ID {user_id} updated successfully", "user": "user"}

@app.delete("/users/{user_id}")
async def delete_user(user_id: int):
    return {"message": f"User with ID {user_id} deleted successfully"}  