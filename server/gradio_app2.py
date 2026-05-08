import logging
import os
import tempfile
import time

import gradio as gr
import numpy as np
import ray
import rembg
import torch
from PIL import Image
from functools import partial

from tsr.system import TSR
from tsr.utils import remove_background, resize_foreground, to_gradio_3d_orientation

from fastapi.responses import FileResponse

import argparse

#fenggehua
from manager.reqq import *
from db.datebase import Model


if torch.cuda.is_available():
    device = "cuda:0"
else:
    device = "cpu"

model = TSR.from_pretrained(
    # "stabilityai/TripoSR",
    "./model",
    config_name="config.yaml",
    weight_name="model.ckpt",
)

# adjust the chunk size to balance between speed and memory usage
model.renderer.set_chunk_size(8192)
model.to(device)

rembg_session = rembg.new_session()


def check_input_image(input_image):
    if input_image is None:
        raise gr.Error("No image uploaded!")


def preprocess(input_image, do_remove_background, foreground_ratio):
    def fill_background(image):
        image = np.array(image).astype(np.float32) / 255.0
        image = image[:, :, :3] * image[:, :, 3:4] + (1 - image[:, :, 3:4]) * 0.5
        image = Image.fromarray((image * 255.0).astype(np.uint8))
        return image

    if do_remove_background:
        image = input_image.convert("RGB")
        image = remove_background(image, rembg_session)
        image = resize_foreground(image, foreground_ratio)
        image = fill_background(image)
    else:
        image = input_image
        if image.mode == "RGBA":
            image = fill_background(image)
    return image

def base64ToPIL(base64code):
    encoding = base64code.split(";")[1].split(",")[1]
    image_data = base64.b64decode(encoding)
    img = Image.open(io.BytesIO(image_data))
    return img


#加了token和db参数，gradio会暂时用不了
# @ray.remote(num_gpus=2)
def generate(payload, token, db, formats=["obj", "glb"]):
    image = base64ToPIL(payload.input_img)
    img = preprocess(image, False, 0.9)
    scene_codes = model(image, device=device)
    mesh = model.extract_mesh(scene_codes, resolution=256)[0]
    mesh = to_gradio_3d_orientation(mesh)
    rv = []
    user = get_current_active_user(token,db)
    owner_id = user.id

    model_path = ''

    for format in formats:
        mesh_path = tempfile.NamedTemporaryFile(suffix=f".{format}", delete=False)
        mesh.export(mesh_path.name)
        rv.append(mesh_path.name)
        model_path = mesh_path.name
        model_record = Model(owner_id=owner_id, model_path=model_path)
        db.add(model_record)
        db.commit()
    # return rv
    print(model_path)
    public_url = updateToAliyun(model_path, token, db)
    return public_url
    # return FileResponse(model_path, media_type="model/gltf-binary")



def run_example(image_pil):
    preprocessed = preprocess(image_pil, False, 0.9)
    mesh_name_obj, mesh_name_glb = generate(preprocessed, 256, ["obj", "glb"])
    return preprocessed, mesh_name_obj, mesh_name_glb


with gr.Blocks(title="ToonSpring") as interface:

    with gr.Tab(label="图片风格化"):
        with gr.Row():

            with gr.Column():
                # height = gr.Slider(minimum=0, maximum=1080, step=1, label="高度", value=512)
                # width = gr.Slider(minimum=0, maximum=1080, step=1, label="宽度", value=512)
                # samplingMethod = gr.Dropdown(["Euler a", "DPM2", "UniPC", "DPM++ SDE Karras"], label="采样器",
                #                              value="DPM++ SDE Karras")
                # steps = gr.Slider(minimum=1, maximum=1080, step=1, label="步数", value=28)
                steps= gr.Number(value=100, visible=False)

                # seeds = gr.Textbox(label="种子", value=-1)
                lora1 = gr.Dropdown(["动物森友会风格", "简约风"], label="风格选择1",
                                             value="")
                lora2 = gr.Dropdown(["手办风"], label="风格选择2",
                                             value="")
                prompt = gr.Textbox(label="提示词")
                # maskBlur = gr.Slider(minimum=0, maximum=64, step=1, label="锐度", value=8)
                maskBlur = gr.Number(value=8, visible=False)
                # batch_size = gr.Slider(minimum=1, maximum=8, step=1, label="生成数量", value=1)
                # do_remove_background = gr.Checkbox(
                #     label="Remove Background", value=True
                # )
                do_remove_background = gr.Number(value=True, visible=False)
                # foreground_ratio = gr.Slider(
                #     label="Foreground Ratio",
                #     minimum=0.5,
                #     maximum=1.0,
                #     value=0.85,
                #     step=0.05,
                # )
                foreground_ratio = gr.Number(value=0.85, visible=False)

                with gr.Row():
                    init_img = gr.Image(
                        image_mode="RGBA",
                        sources="upload",
                        type="pil",
                        elem_id="content_image", label="输入图片")

                    processed_image1 = gr.Image(label="图片处理", interactive=False)

            with gr.Column():
                out_put_img = gr.Image()
                btn_gererate = gr.Button()
                # def test_img2img(height: str, width: str, samplingMethod: str, steps: str, seeds: str, prompt: str, maskBlur: int, batch_size: int, init_img):
            btn_gererate.click(fn=check_input_image, inputs=[init_img]).success(
                fn=preprocess,
                inputs=[init_img,do_remove_background, foreground_ratio],
                outputs=[processed_image1],
            ).success(
                fn=test_img2img,
                inputs=[steps, prompt, maskBlur,lora1, lora2, processed_image1],
                outputs=out_put_img
                )
            # btn_NEXT_html = gr.HTML('''<html>
            #                     <head>
            #                         <title></title>
            #                         <style>
            #                             .orange-button {
            #                                 background-color: orange; /* 橘黄色背景 */
            #                                 border: none;
            #                                 color: white; /* 白色文字 */
            #                                 padding: 20px 40px; /* 增加上下填充至20px，左右填充至40px */
            #                                 text-align: center;
            #                                 text-decoration: none;
            #                                 display: inline-block;
            #                                 font-size: 20px; /* 增大字体大小 */
            #                                 margin: 4px 2px;
            #                                 cursor: pointer;
            #                                 border-radius: 8px; /* 增大圆角边框 */
            #                                 width: 200px; /* 设置按钮宽度 */
            #                                 height: 60px; /* 设置按钮高度 */
            #                                 box-sizing: border-box; /* 确保宽度和高度包括padding和border */
            #                             }
            #                         </style>
            #                     </head>
            #                     <body>
            #
            #                     <a href="https://www.google.com" class="orange-button" target="_blank">NEXT</a>
            #
            #                     </body>
            #                     </html>''')
    with gr.Tab(label="文生图"):
        with gr.Row():
            with gr.Column():
                # height = gr.Slider(minimum=0, maximum=1080, step=1, label="高度", value=512)
                # width = gr.Slider(minimum=0, maximum=1080, step=1, label="宽度", value=512)
                height=gr.Number(value=512, visible=False)
                width = gr.Number(value=512, visible=False)
                # samplingMethod = gr.Dropdown(["Euler a", "DPM2", "UniPC", "DPM++ SDE Karras"], label="采样器",
                #                              value="DPM++ SDE Karras")
                # steps = gr.Slider(minimum=1, maximum=1080, step=1, label="步数", value=28)
                # seeds = gr.Textbox(label="种子", value=-1)
                samplingMethod = gr.Number(value="DPM++ SDE Karras", visible=False)
                steps = gr.Number(value=50, visible=False)
                seeds = gr.Number(value=-1, visible=False)

                prompt = gr.Textbox(label="提示词")
                # maskBlur = gr.Slider(minimum=0, maximum=64, step=1, label="锐度", value=8)
                # batch_size = gr.Slider(minimum=1, maximum=8, step=1, label="生成数量", value=1)
                maskBlur = gr.Number(value=8, visible=False)
                #batch_size = gr.Number(value=1, visible=False)
                lora1 = gr.Dropdown(["动物森友会风格", "简约风","卡通物品风", "手办风"], label="风格选择1",
                                    value="")

                # lora2 = ''
            with gr.Column():
                out_put_img = gr.Image()
                btn_gererate = gr.Button()
                # def test_img2img(height: str, width: str, samplingMethod: str, steps: str, seeds: str, prompt: str, maskBlur: int, batch_size: int, init_img):
            btn_gererate.click(fn=test_txt2img,
                               inputs=[steps, seeds, prompt, maskBlur,  lora1],
                               outputs=out_put_img
                               )
    with gr.Tab(label="3D模型生成"):
        # gr.Markdown(
        #     """
        # # GongZai Demo
        #
        #    """
        # )
        with gr.Row(variant="panel"):
            with gr.Column():
                with gr.Row():
                    input_image = gr.Image(
                        label="输入图片",
                        image_mode="RGBA",
                        sources="upload",
                        type="pil",
                        elem_id="content_image",
                    )
                    processed_image = gr.Image(label="处理图片", interactive=False)
                with gr.Row():
                    with gr.Group():
                        do_remove_background = gr.Checkbox(
                            label="抠图", value=True
                        )
                        # foreground_ratio = gr.Slider(
                        #     label="前景比例",
                        #     minimum=0.5,
                        #     maximum=1.0,
                        #     value=0.85,
                        #     step=0.05,
                        # )
                        # mc_resolution = gr.Slider(
                        #     label="Marching Cubes Resolution",
                        #     minimum=32,
                        #     maximum=320,
                        #     value=256,
                        #     step=32
                        # )
                        foreground_ratio = gr.Number(value=0.85, visible=False)
                        mc_resolution = gr.Number(value=256, visible=False)
                with gr.Row():
                    submit = gr.Button("生成", elem_id="generate", variant="primary")
            with gr.Column():
                with gr.Tab("OBJ"):
                    output_model_obj = gr.Model3D(
                        label="输入模型 (OBJ 格式)",
                        interactive=False,
                    )
                #     gr.Markdown("Note: The model shown here is flipped. Download to get correct results.")
                with gr.Tab("GLB"):
                    output_model_glb = gr.Model3D(
                        label="输出模型 (GLB 格式)",
                        interactive=False,
                    )
                #     gr.Markdown("Note: The model shown here has a darker appearance. Download to get correct results.")
        with gr.Row(variant="panel"):
            gr.Examples(
                examples=[
                    "excemple2/monkey.png",
                    "excemple2/nangua.png",
                    "excemple2/per1.png",
                    "excemple2/luffy.jpeg",
                    "excemple2/tiger.png",
                    "excemple2/chair.png",
                    "excemple2/banana.png",
                    "excemple2/kun.png",

                ],
                inputs=[input_image],
                outputs=[processed_image, output_model_obj, output_model_glb],
                cache_examples=False,
                fn=partial(run_example),
                label="案例",
                examples_per_page=20,
            )
    submit.click(fn=check_input_image, inputs=[input_image]).success(
        fn=preprocess,
        inputs=[input_image, do_remove_background, foreground_ratio],
        outputs=[processed_image],
    ).success(
        fn=generate,
        inputs=[processed_image, mc_resolution],
        outputs=[output_model_obj, output_model_glb],
    )

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--username', type=str, default=None, help='Username for authentication')
    parser.add_argument('--password', type=str, default=None, help='Password for authentication')
    parser.add_argument('--port', type=int, default=8081, help='Port to run the server listener on')
    parser.add_argument("--listen", action='store_true', help="launch gradio with 0.0.0.0 as server name, allowing to respond to network requests")
    parser.add_argument("--share", action='store_true', help="use share=True for gradio and make the UI accessible through their site")
    parser.add_argument("--queuesize", type=int, default=1, help="launch gradio queue max_size")
    args = parser.parse_args()
    interface.queue(max_size=args.queuesize)
    interface.launch(
        auth=(args.username, args.password) if (args.username and args.password) else None,
        share=args.share,
        server_name="0.0.0.0" if args.listen else None, 
        server_port=args.port,
        #share=True,
    )