from fastapi import FastAPI
from task_requests import TaskCreateRequest
from enums import Priority, TaskStatus

app = FastAPI(
    title="My FastAPI Application",
    version="1.0.0",
    description="This is a sample FastAPI application.",
    contact={
        "email": "john.doe@example.com"
    }
)

@app.post("/createtask")
async def create_task_request(data: TaskCreateRequest):
    return {"message": "Task created successfully", "task": data.dict()}

@app.get("/tasks")
async def get_tasks(priority: Priority, status: TaskStatus):
    tasks = [
        TaskCreateRequest(
            title="Task 1",
            description="This is the first task",
            estimated_hours=2.5,
            task_code="TSK-001",
            priority=Priority.HIGH,
            status=TaskStatus.TODO
        ),
        TaskCreateRequest(
            title="Task 2",
            description="This is the second task",
            estimated_hours=3.0,
            task_code="TSK-002",
            priority=Priority.MEDIUM,
            status=TaskStatus.IN_PROGRESS
        ),
        TaskCreateRequest(
            title="Task 3",
            description="This is the third task",
            estimated_hours=1.5,
            task_code="TSK-003",
            priority=Priority.LOW,
            status=TaskStatus.DONE
        )
    ]
    return [task for task in tasks if task.priority == priority and task.status == status]

    user_with_name = [user for user in users if user["name"]  == name]
    if not user_with_name:
        raise HTTPException(status_code=404, detail="User not found") 
    
@app.get("/priorities")
async def get_priorities():    
    return Priority.__members__

@app.get("/task_statuses")
async def get_task_statuses():    
    return TaskStatus.__members__
