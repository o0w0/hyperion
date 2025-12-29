import uvicorn
import asyncio
import threading
from planner.scheduler import TaskScheduler
from planner.grpc_server import serve_grpc
from planner.api import app, scheduler_instance
import planner.api

def main():
    scheduler = TaskScheduler()
    planner.api.scheduler_instance = scheduler
    grpc_server = serve_grpc(scheduler, port=50051)
    print("Starting REST API on port 8000...")
    uvicorn.run(app, host="0.0.0.0", port=8000)
    grpc_server.stop(0)

if __name__ == "__main__":
    main()
