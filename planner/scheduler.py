from typing import Optional, Dict
from planner.proto import hyperion_pb2

class TaskScheduler:
    def __init__(self):
        self.pending_tasks = []

    def get_task(self, capabilities: hyperion_pb2.ResourceCapabilities) -> Optional[hyperion_pb2.TaskAssignment]:
        if not self.pending_tasks:
            return hyperion_pb2.TaskAssignment(
                task_id="wait_001",
                type=hyperion_pb2.TaskAssignment.WAIT
            )
        return self.pending_tasks.pop(0)

    def queue_task(self, task: hyperion_pb2.TaskAssignment):
        self.pending_tasks.append(task)
