import onnx

model = onnx.load("mrz_detection_20250222_fp32.onnx")

for node in model.graph.node:
    print(node.op_type)