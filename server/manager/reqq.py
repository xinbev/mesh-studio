import queue
import threading
import time
import copy
import uuid
from datetime import timedelta, datetime, timezone
from typing import Union
from jose import jwt, JWTError
import requests
from PIL import Image
import oss2

from api import api
from fastapi import HTTPException, Depends, status
import bcrypt
from config import (
    pwd_context,
    SECRET_KEY,
    ALGORITHM,
    ACCESS_TOKEN_EXPIRE_MINUTES,
    OSS_ACCESS_KEY_ID,
    OSS_ACCESS_KEY_SECRET,
    OSS_ENDPOINT,
    OSS_BUCKET_NAME,
)
import base64

from db.models import Img2imgArgs, Txt2imgArgs, Txt2imgModel, Img2imfModel, To3dModel
from db.datebase import User, Request, Model, Property

from io import BytesIO
import numpy as np
from PIL import Image, ImageDraw
import io
#end

# 阿里云 OSS 客户端。公开仓库不要提交真实密钥，请通过环境变量配置。
auth = oss2.Auth(OSS_ACCESS_KEY_ID, OSS_ACCESS_KEY_SECRET)
bucket = oss2.Bucket(auth, OSS_ENDPOINT, OSS_BUCKET_NAME)

current_request = {}
final_results = {}
current_options = {}
result_img_path = ""

class QueueMonitor:
    def __init__(self, q):
        self.q = q
        self.monitor_thread = threading.Thread(
            target=self.monitor_queue, daemon=True)
        self.monitor_thread.start()

    def get_queue_size(self):
        return self.q.qsize()

    def monitor_queue(self):
        while True:
            current_size = self.get_queue_size()
            if current_size > 0:
                self.queue_has_items()
            time.sleep(1)  # check the queue every second

    def queue_has_items(self):
        print(f"Queue has items. Current size: {self.get_queue_size()}")
        self.callback_function()

    def callback_function(self):
        start_process_queue()


requests_queue = queue.Queue(20)

# Create a QueueMonitor object with the Queue
monitor = QueueMonitor(requests_queue)


def start_process_queue():
    global current_request
    global final_results
    if ((current_request.get("status") != "pending") and (current_request.get("status") != "processing")):
        if not requests_queue.empty():
            current_request = requests_queue.get()
            current_request["status"] = "processing"
            print("current_request is processing", current_request.get(
                "request_id"), current_request.get("status"))
            request_options = current_request.get("options")
            compare_options(request_options)
            if (current_request.get("type") == "txt2img"):
                res = api.txt2img(current_request.get("payload"))
                final_request = copy.deepcopy(current_request)
                final_request["status"] = "done"
                final_request["result"] = res
                final_results[final_request.get("request_id")] = final_request
                print("request is complete", final_request.get(
                    "request_id"), final_request.get("status"))
                current_request["status"] = "finishing"
            if (current_request.get("type") == "img2img"):
                res = api.img2img(current_request.get("payload"))
                final_request = copy.deepcopy(current_request)
                final_request["status"] = "done"
                final_request["result"] = res
                final_results[final_request.get("request_id")] = final_request
                print("request is complete", final_request.get(
                    "request_id"), final_request.get("status"))
                current_request["status"] = "finishing"



def add_req_queue(payload, type):
    # try:
    #     api.get_options()
    # except:
    #     raise HTTPException(
    #         status_code=500, detail="No options found, please check backend is running correctly.")

    filter_data = {}
    options = {}

    for k, v in payload.items():
        if (k == "options"):
            options = v
        if payload[k] != None:
            filter_data[k] = v

    request_id = str(uuid.uuid4())
    temp_request = {
        "type": type,
        "payload": filter_data,
        "request_id": request_id,
        "status": "pending",
        "options": options
    }
    requests_queue.put(temp_request)
    print("add request into queue, pending", request_id)
    return temp_request

def check_variable_in_queue(q, var):
    queue_as_list = list(q.queue)
    pending_requests = []
    for i in queue_as_list:
        pending_requests.append(i.get("request_id"))
    if var in pending_requests:
        print(f"{var} is in the queue.")
        return pending_requests.index(var)
    else:
        print(f"{var} is not in the queue.")
        return -1

def save_base64_image_to_file(base64_string, file_path, token, db):
    # 解码base64字符串为字节数据
    image_data = base64.b64decode(base64_string)

    # 将字节数据写入文件
    with open(file_path, 'wb') as file:
        file.write(image_data)

    user = get_current_active_user(token, db)
    owner_id = user.id
    request = Request(img_path=file_path, owner_id=owner_id)
    db.add(request)
    db.commit()
    print("图片保存成功！")


def updateToAliyun(local_path, token, db):
    oss_path = "test/" + local_path.split('\\')[-1]
    try:
        # 上传图片到 OSS
        bucket.put_object_from_file(oss_path, local_path)
        bucket.put_bucket_acl(oss2.BUCKET_ACL_PUBLIC_READ_WRITE)
        print('资产上传至云服务器成功')
        public_url = f'http://{bucket_name}.{endpoint}/{oss_path}'

        #把url保存到数据库
        user = get_current_active_user(token, db)
        owner_id = user.id
        property = Property(owner_id=owner_id, url=public_url)
        db.add(property)
        db.commit()
        return public_url
    except oss2.exceptions.OssError as e:
        # 打印 OSS 服务返回的错误信息
        print('Failed to upload the image: %s' % e)
    except Exception as e:
        # 打印其他可能的错误信息
        print('An unexpected error occurred: %s' % e)

def get_result(request_id, token, db):
    global final_results
    global result_img_path
    print("final_results", final_results.keys(), request_id)
    if (request_id in final_results):
        print("Found final result", request_id)
        # 请求完成
        # 将此次结果存在数据库里面
        res = final_results[request_id]["result"]["images"]

        result_img_path = "D:\GZ\TripoSR\imgs\\" + str(uuid.uuid4()) + ".png"
        save_base64_image_to_file(final_results[request_id].get("result").get("images")[0],
                                  result_img_path, token, db)

        public_url = updateToAliyun(result_img_path, token, db)
        final_results[request_id]["url"] = public_url
        return final_results[request_id]

    elif (request_id == current_request.get("request_id")):
        res = api.progress()
        temp_res = current_request
        temp_res["result"] = res
        return temp_res
    else:
        index = check_variable_in_queue(requests_queue, request_id)
        if (index > -1):
            return {"status": "pending", "request_id": request_id, "pending_count": index + 1}
        else:
            return {"status": "not_found"}

def get_all_images(token, db):
    user = get_current_user(token, db)
    id = user.id
    requests = db.query(Request).filter_by(owner_id=id).all()
    # requests.get("img_paths").get("")
    # base64_img = open("")

    return {"img_paths": requests}

def get_all_models(token , db):
    user = get_current_user(token, db)
    id = user.id
    models = db.query(Model).filter_by(owner_id=id).all()

    return {"model_path": models}

def compare_options(options):
    global current_options
    is_change = False
    print("compare_options", options)
    for k, v in options.items():
        if (current_options.get(k) != v):
            is_change = True
            break

    if (is_change):
        current_options = copy.deepcopy(options)
        print("start to set options to api", current_options)
        api.set_options(options)

def img2base64(file_path):
    cleaned_path = file_path.replace('"', '')
    with open(cleaned_path, "rb") as image_file:
        # 将图片文件读取为二进制数据
        image_binary = image_file.read()

        # 使用base64模块进行编码
        image_base64 = base64.b64encode(image_binary)

        # 将bytes类型转换为字符串类型（如果需要）
        image_base64_str = image_base64.decode('utf-8')
        return image_base64_str

def comfyui(payload, token, db):
    data = {"input_img": payload.input_img}
    url = "http://127.0.0.1:5002/img2img"
    response = requests.post(url, json=data)
    print("comfyui的图片保存成功！")
    user = get_current_active_user(token, db)
    image_path=""

    if(response.status_code == 200):
        image_path = response.text
        request = Request(owner_id=user.id, img_path=image_path)
        db.add(request)
        db.commit()
        public_url = updateToAliyun(image_path, token, db)
        return public_url
    else:
        print("Fail to request")
        return {"code":500, "message":"comfyui失败"}


def test_img2img(payload: Img2imfModel, token, db):
    steps = payload.steps
    prompt = payload.prompt
    maskBlur = payload.maskBlur
    lora1 = payload.lora1
    lora2 = payload.lora2
    init_img = payload.init_img

    # image = Image.fromarray(np.uint8(init_img)).convert('RGB')
    # # 将图像数据转换为Base64编码的字符串
    # buffered = io.BytesIO()
    # image.save(buffered, format="PNG")
    # base64_image = base64.b64encode(buffered.getvalue()).decode('utf-8')
    # 中间件的img2img
    prompt += ",chibi,3D style,cartoon, clean background"
    lora_dict={
        "动物森友会风格": ",<lora:ach02-000010:1>,chibi",
        "简约风": ",<lora:3dcute:1>,3d, blender, tinycore, toycore, sculpture",
        "手办风": ",<lora:3dcharacter:1>,3dcharacter",
    }
    if(lora1):
        prompt += lora_dict[lora1]
    if(lora2):
        prompt += lora_dict[lora2]
    # 以下参数非必要不改动，随便改一个可能导致出错
    payload = Img2imgArgs(
        height=512,
        width=512,
        sampler_index="DPM++ SDE Karras",
        prompt=prompt,
        batch_size=1,
        seed=-1,
        steps=str(steps),
        init_images=[init_img],
        resize_mode=0,
        denoising_strength=1.0,
        image_cfg_scale=7,
        mask=None,
        mask_blur=maskBlur,
        inpainting_fill=2,
        inpaint_full_res=True,
        inpaint_full_res_padding=32,
        inpainting_mask_invert=1,
        initial_noise_multiplier=0,
        subseed=-1,
        subseed_strength=0,
        seed_resize_from_h=-1,
        seed_resize_from_w=-1,
        eta=1.0,
        s_min_uncond=0,
        s_churn=0,
        s_tmax=0,
        s_tmin=0,
        s_noise=1,
        restore_faces=False,
        tilling=False,
        styles=["cute"],
        sampler_name="DPM++ SDE Karras",
        n_iter=1,
        negative_prompt="glasses,NSFW,(worst quality:2),(low quality:2),(normal quality:2), lowres, normal quality,((monochrome)),((grayscale)), skinspots, acnes, skin blemishes, age spot,(ugly:1.331),(duplicate:1.331),(morbid:1.21),(mutilated:1.21),(tranny:1.331),mutated hands,(poorly drawn hands:1.5), blurry,(bad anatomy:1.21),(bad proportions:1.331), extra limbs,(disfigured:1.331),(missing arms:1.331),(extra legs:1.331),(fused fingers:1.61051),(too many fingers:1.61051)(unclear eyes:1.331), lowers, bad hands, missing fingers, extra digit, bad hands, missing fingers,((extra arms andlegs)),",
        override_settings={
            'sd_model_checkpoint': "anything-v5-PrtRE.safetensors [7f96a1a9ca]"
        },
        include_init_images=False,
        send_images=True,
        save_images=False,
        override_settings_restore_afterwards=True,
        script_args=[
            {}
        ],
        script_name="",
        options={},
        do_not_save_grid=True,
        do_not_save_samples=True,
        tiling=False,
        cfg_scale=7,

        alwayson_scripts={
            "ControlNet": {
                "args": [

                    {
                        # 处理边缘
                        "enabled": True,
                        "module": "softedge_hed",
                        "model": "control_v11p_sd15s2_lineart_anime_fp16 [c58f338b]",
                        # "weight": 1,
                        "weight": 2,
                        "input_image": init_img,
                        "guidance_start": 0,
                        "guidance_end": 1,
                        "control_mode": 1,
                        "pixel_perfect": True,
                        "resize_mode": 0,
                    },
                    {
                        # 深度，处理场景和交叉姿势，固定姿势，会限制ai的拓展性
                        "enabled": True,
                        "module": "depth_leres++",
                        "model": "control_v11f1p_sd15_depth_fp16 [4b72d323]",
                        "weight": 5,
                        "input_image": init_img,
                        "guidance_start": 0,
                        "guidance_end": 1,
                        "control_mode": 1,
                        "pixel_perfect": True,
                        "resize_mode": 0,
                    },
                    {
                        # 动作
                        "enabled": True,
                        "module": "openpose_face",
                        "model": "control_v11p_sd15_openpose_fp16 [73c2b67d]",
                        "weight": 4,
                        "input_image": init_img,
                        "guidance_start": 0,
                        "guidance_end": 1,
                        "control_mode": 1,
                        "pixel_perfect": True,
                        "resize_mode": 0,
                    },
                    {
                        # tile
                        "enabled": True,
                        "module": "tile_resample",
                        "model": "control_v11f1e_sd15_tile_fp16 [3b860298]",
                        "weight": 4,
                        "input_image": init_img,
                        "guidance_start": 0,
                        "guidance_end": 1,
                        "control_mode": 1,
                        "pixel_perfect": True,
                        "resize_mode": 0,
                    },
                    {
                        "enabled": True,
                        "module": "reference_only",
                        "model": None,
                        "weight": 1,
                        "input_image": init_img,
                        "guidance_start": 0,
                        "guidance_end": 1,
                        "control_mode": 1,
                        "pixel_perfect": True,
                        "resize_mode": 0,
                    }
                ]
            }
        }
    )
    res = add_req_queue(payload=payload.dict(), type="img2img")

    # progress
    while True:
        response = get_result(res.get("request_id"), token, db)
        if (response.get("status") == "done"):
            break
        time.sleep(4)
    return response["url"]
    # result_base64_img = response.get("result").get("images")
    # return result_base64_img
    # print(f"\nres={response}\n")
    # result_img = base64.b64decode(result_base64_img[0])
    # img = Image.open(BytesIO(result_img))
    # img_np = np.array(img)
    # return img_np
    # return result_img_path


def test_txt2img(payload: Txt2imgModel,
                 token, db):
    prompt = payload.prompt
    steps = payload.steps
    lora1 = payload.lora1
    maskBlur = payload.maskBlur


    prompt += ",3d,cartoon, clean background,white_background"
    lora_dict2 = {
        "动物森友会风格": ",<lora:ach02-000010:1>,chibi",
        "简约风": ",<lora:3dcute:1>,3d, blender, tinycore, toycore, sculpture",
        "手办风": ",<lora:3dcharacter:1>,3dcharacter",
        "卡通物品风": ",<lora:3dzujianV3-000010:1>"
    }

    prompt += lora_dict2[lora1]
    #以下参数非必要不改动，随便改一个可能导致出错
    payload = Txt2imgArgs(
        firstphase_width=512,
        firstphase_height=512,
        hr_scale=2,
        enable_hr=True,
        sampler_index="DPM++ SDE Karras",
        prompt=prompt,
        batch_size=1,
        seed="-1",
        steps=str(steps),
        resize_mode=0,
        denoising_strength=1.0,
        image_cfg_scale=7,
        mask=None,
        mask_blur=maskBlur,
        inpainting_fill=2,
        inpaint_full_res=True,
        inpaint_full_res_padding=32,
        inpainting_mask_invert=1,
        initial_noise_multiplier=0,
        subseed=-1,
        subseed_strength=0,
        seed_resize_from_h=-1,
        seed_resize_from_w=-1,
        eta=1.0,
        s_min_uncond=0,
        s_churn=0,
        s_tmax=0,
        s_tmin=0,
        s_noise=1,
        restore_faces=False,
        tilling=False,
        styles=["cartoon"],
        sampler_name="DPM++ SDE Karras",
        n_iter=1,
        negative_prompt="NSFW,(worst quality:2),(low quality:2),(normal quality:2), lowres, normal quality,((monochrome)),((grayscale)), skinspots, acnes, skin blemishes, age spot,(ugly:1.331),(duplicate:1.331),(morbid:1.21),(mutilated:1.21),(tranny:1.331),mutated hands,(poorly drawn hands:1.5), blurry,(bad anatomy:1.21),(bad proportions:1.331), extra limbs,(disfigured:1.331),(missing arms:1.331),(extra legs:1.331),(fused fingers:1.61051),(too many fingers:1.61051)(unclear eyes:1.331), lowers, bad hands, missing fingers, extra digit, bad hands, missing fingers,((extra arms andlegs)),",
        override_settings={
            'sd_model_checkpoint': "anything-v5-PrtRE.safetensors [7f96a1a9ca]"
        },
        #include_init_images=False,
        send_images=True,
        save_images=False,
        override_settings_restore_afterwards=True,
        script_args=[
            {}
        ],
        script_name="",
        options={},
        do_not_save_grid=True,
        do_not_save_samples=True,
        tiling=False,
        cfg_scale=7,
        hr_upscaler="Latent",
        hr_second_pass_steps=0,
        hr_resize_x=0,
        hr_resize_y=0,
        width=512,
        height=512,
        save_image=False,
        alwayson_scripts={}
    )
    res = add_req_queue(payload=payload.dict(), type="txt2img")

    # progress
    while True:
        response = get_result(res.get("request_id"), token, db)
        if (response.get("status") == "done"):
            break
        time.sleep(4)

    return response["url"]
    # print("result_base64_img = response.get(result).get(images)")
    # result_img = base64.b64decode(result_base64_img[0])
    # print("result_img = base64.b64decode(result_base64_img[0])")
    # img = Image.open(BytesIO(result_img))
    # img_np = np.array(img)
    # return img_np
    # return result_img_path

def hash_password(password: str) -> str:
    # 使用 bcrypt 来生成哈希密码
    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
    # 返回哈希密码的字符串表示
    return hashed_password.decode('utf-8')


def verify_password(plain_password: str, hashed_password: str) -> bool:
    # 使用 bcrypt 来验证密码
    return bcrypt.checkpw(plain_password.encode('utf-8'), hashed_password.encode('utf-8'))


def _register(account: str, password: str, name: str, db):
    password = hash_password(password)
    user = db.query(User).filter_by(account=account).first()
    if user is not None:
        return {"restult": "error", "message": "账号已被注册!"}
    new_user = User(account=account, password=password, name=name, disabled=1)
    db.add(new_user)
    db.commit()
    return {"restult": "right", "message": "注册成功!"}

#创建有用的token的工具函数
def create_access_token(data: dict, expires_delta: Union[timedelta, None] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=90)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

#db
def decode_token(token, db):
    user = db.query(User).filter_by(token=token).first()
    return user


def get_current_user(token, db):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    user = db.query(User).filter_by(name=username).first()
    if user is None:
        raise credentials_exception
    return user

def get_current_active_user(token, db):
    current_user = get_current_user(token, db)
    if current_user.disabled == 0:
        return {"restult":"error", "message":"账号不可用!"}
    return current_user

def authenticate_user(db, username: str, password: str):
    user = db.query(User).filter_by(name=username).first()
    if not user:
        return False
    if not verify_password(password, user.password):
        return False
    return user

def login_for_access_token(form_data, db):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.name}, expires_delta=access_token_expires
    )
    #return Token(access_token=access_token, token_type="bearer")
    return {"access_token": access_token, "token_type": "bearer"}

