import cv2
import numpy as np
import insightface
from insightface.app import FaceAnalysis

class FaceSwapCore:
    def __init__(self, use_gpu=False):
        ctx_id = 0 if use_gpu else -1

        self.app = FaceAnalysis(name="buffalo_l")
        self.app.prepare(ctx_id=ctx_id, det_size=(640, 640))

        self.swapper = insightface.model_zoo.get_model(
            "inswapper_128.onnx",
            root=".",
            download=False
        )

    def get_faces(self, img):
        faces = self.app.get(img)
        return sorted(faces, key=lambda x: x.bbox[0])

    def swap_face_image(self, img_source, face_index, img_swap):
        faces = self.get_faces(img_source)
        src_faces = self.get_faces(img_swap)

        if not faces or not src_faces:
            return img_source

        if face_index >= len(faces):
            return img_source

        return self.swapper.get(
            img_source,
            faces[face_index],
            src_faces[0],
            paste_back=True
        )