.PHONY: proto install-planner install-visualizer

install-planner:
	pip install -r planner/requirements.txt

proto:
	python -m grpc_tools.protoc -Iproto --python_out=planner/proto --grpc_python_out=planner/proto proto/hyperion.proto
	# Fix import in generated grpc file
	sed -i 's/import hyperion_pb2/from . import hyperion_pb2/' planner/proto/hyperion_pb2_grpc.py

install-visualizer:
	cd visualizer && npm install

run-planner:
	export PYTHONPATH=$$PYTHONPATH:. && python -m planner.main

run-visualizer:
	cd visualizer && npm start
