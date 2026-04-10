import onnx

model = onnx.load("mrz_recognition_20250221_fp32.onnx")

for node in model.graph.node:
    print(node.op_type)