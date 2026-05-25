import gradio as gr
import cv2
import numpy as np
from core import FaceSwapCore


swapper = FaceSwapCore(use_gpu=False)

def swap_face_ui(source_img, swap_img):
    if source_img is None or swap_img is None:
        return None

    source_bgr = cv2.cvtColor(source_img, cv2.COLOR_RGB2BGR)
    swap_bgr = cv2.cvtColor(swap_img, cv2.COLOR_RGB2BGR)

    result_bgr = swapper.swap_face_image(
        img_source=source_bgr,
        face_index=0,          
        img_swap=swap_bgr
)


    result_rgb = cv2.cvtColor(result_bgr, cv2.COLOR_BGR2RGB)
    return result_rgb


custom_css = """

html, body, #root, .gradio-container {
    background-color: #000000 !important;
    color: #5ee7ff;
    animation: fadeIn 1.2s ease-in;Logistic Regression predicts the probability of something happening — like whether an email is spam or not.
It outputs values between 0 and 1 using the sigmoid function and then converts that probability into a class
}

@keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
}

h1 {
    text-align: center;
    font-size: 42px;
    letter-spacing: 3px;
    color: #5ee7ff;
    text-shadow: 0 0 18px rgba(94,231,255,0.7);
}


@keyframes glowPulse {
    0% { box-shadow: 0 0 15px rgba(94,231,255,0.3); }
    50% { box-shadow: 0 0 35px rgba(94,231,255,0.9); }
    100% { box-shadow: 0 0 15px rgba(94,231,255,0.3); }
}


.card-blue {
    border: 2px solid #4cc9f0;
    border-radius: 16px;
    padding: 15px;
    box-shadow: 0 0 25px rgba(76,201,240,0.3);
    transition: transform 0.3s ease, box-shadow 0.3s ease;
}

.card-blue:hover {
    transform: scale(1.02);
    box-shadow: 0 0 40px rgba(94,231,255,0.8);
}

.swap-btn {
    background: linear-gradient(135deg, #6a5cff, #4cc9f0);
    color: white;
    font-size: 18px;
    border-radius: 14px;
    padding: 10px 22px;
    box-shadow: 0 0 25px rgba(76,201,240,0.6);
    animation: pulseBtn 2.5s infinite;
}

@keyframes pulseBtn {
    0% { box-shadow: 0 0 18px rgba(76,201,240,0.4); }
    50% { box-shadow: 0 0 35px rgba(94,231,255,1); }
    100% { box-shadow: 0 0 18px rgba(76,201,240,0.4); }
}


.gr-box, .gr-input, .gr-panel, .gr-image {
    background-color: #000000 !important;
    border: 1px solid #5ee7ff !important;
}

.gr-image canvas, .gr-image img {
    background-color: #000000 !important;
}

textarea, input, label, span {
    color: #5ee7ff !important;
}

*:focus {
    outline: none !important;
    box-shadow: none !important;
}
"""



with gr.Blocks(css=custom_css, title="Face Fusion") as demo:


    gr.Markdown("<h1>FACE FUSION</h1>")





    with gr.Row():
        with gr.Column(elem_classes="card-blue"):
            source_image = gr.Image(
                label="Source Image",
                type="numpy"
            )

        with gr.Column(elem_classes="card-blue"):
            swap_image = gr.Image(
                label="Swap Face Image",
                type="numpy"
            )


    swap_btn = gr.Button("Swap Face", elem_classes="swap-btn")

    output_image = gr.Image(label="Output Image")

    swap_btn.click(
        fn=swap_face_ui,
        inputs=[source_image, swap_image],
        outputs=output_image
)

demo.launch()