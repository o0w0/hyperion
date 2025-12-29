from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import time
from planner.scheduler import TaskScheduler
from planner.proto import hyperion_pb2

app = FastAPI(title="Hyperion Planner API")

scheduler_instance: Optional[TaskScheduler] = None

class TaskCreate(BaseModel):
    type: str
    target_binary_url: str
    snapshot_url: str
    initial_corpus_url: str
    engine_config: str

@app.get("/")
async def root():
    return {"message": "Hyperion Planner is running"}

@app.get("/status/agents")
async def get_agents_status():
    return {"agents": []}

@app.post("/tasks")
async def create_task(task: TaskCreate):
    if not scheduler_instance:
        raise HTTPException(status_code=500, detail="Scheduler not initialized")

    task_type_map = {
        "FUZZ": hyperion_pb2.TaskAssignment.FUZZ,
        "MINIMIZE": hyperion_pb2.TaskAssignment.MINIMIZE,
        "ANALYZE": hyperion_pb2.TaskAssignment.ANALYZE
    }

    proto_type = task_type_map.get(task.type.upper(), hyperion_pb2.TaskAssignment.FUZZ)

    new_task = hyperion_pb2.TaskAssignment(
        task_id=f"task_{int(time.time())}",
        type=proto_type,
        target_binary_url=task.target_binary_url,
        snapshot_url=task.snapshot_url,
        initial_corpus_url=task.initial_corpus_url,
        engine_config=task.engine_config
    )

    scheduler_instance.queue_task(new_task)
    return {"status": "queued", "task_id": new_task.task_id}
