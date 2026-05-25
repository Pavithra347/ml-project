from insightface.app import FaceAnalysis
app = FaceAnalysis(name="buffalo_l")
app.prepare(ctx_id=-1)
print("buffalo_l loaded successfully!")

import insightface
swapper = insightface.model_zoo.get_model(
"inswapper_128.onnx",
root=".",
download=False
)
print("InSwapper loaded successfully")