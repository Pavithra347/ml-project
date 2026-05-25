import cv2
from core import FaceSwapCore


swapper = FaceSwapCore(use_gpu=False)


source_img = cv2.imread(r"C:\face_swap\l.jpeg")
swap_face_img = cv2.imread(r"C:\face_swap\r.jpeg")

if source_img is None or swap_face_img is None:
    raise ValueError("Could not load one or both images")


result = swapper.swap_face_image(
    img_source=source_img,
    face_index=0,
    img_swap=swap_face_img
)


cv2.imwrite("output.jpg", result)

print("Face swap completed. Output saved as output.jpg")