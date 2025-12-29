import grpc
import time
from concurrent import futures
from planner.proto import hyperion_pb2
from planner.proto import hyperion_pb2_grpc
from planner.scheduler import TaskScheduler

class AgentService(hyperion_pb2_grpc.AgentServicer):
    def __init__(self, scheduler: TaskScheduler):
        self.scheduler = scheduler

    def PollTask(self, request, context):
        print(f"Agent {request.agent_id} polling for task. Capabilities: {request.capabilities}")
        task = self.scheduler.get_task(request.capabilities)
        return task

    def StreamTelemetry(self, request_iterator, context):
        for telemetry in request_iterator:
            agent_id = telemetry.agent_id
            if telemetry.HasField('stats'):
                print(f"Received stats from {agent_id}: execs_per_sec={telemetry.stats.execs_per_sec}")
            elif telemetry.HasField('log'):
                print(f"Log from {agent_id}: {telemetry.log.message}")
            pass
        yield hyperion_pb2.ControlCommand(command=hyperion_pb2.ControlCommand.CONTINUE)

    def ReportCrash(self, request, context):
        print(f"CRASH REPORTED by {request.agent_id} on task {request.task_id}!")
        return hyperion_pb2.CrashAcknowledgement(stored=True, crash_id="crash_123")

    def UploadSeed(self, request, context):
        print(f"Seed uploaded by {request.agent_id}: {request.input_hash}")
        return hyperion_pb2.SeedAcknowledgement(is_new=True)

def serve_grpc(scheduler: TaskScheduler, port: int = 50051):
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    hyperion_pb2_grpc.add_AgentServicer_to_server(AgentService(scheduler), server)
    server.add_insecure_port(f'[::]:{port}')
    print(f"gRPC Server starting on port {port}...")
    server.start()
    return server
