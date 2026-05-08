import uuid

import uvicorn
from fastapi import FastAPI, HTTPException, Form, Depends
from starlette.responses import Response
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import Depends
from fastapi.security import OAuth2PasswordBearer
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
import ray

from db.models import Img2imgArgs, Txt2imgArgs, ExtraSingleImage,Txt2imgModel, Img2imfModel, To3dModel
from api import api
from config import SessionLocal
from manager.reqq import login_for_access_token, get_current_active_user, _register, get_all_images, \
    get_all_models, comfyui
from manager import reqq
from gradio_app2 import generate

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")#tokenUrl指向./token


@app.get("/")
def root():
    return {"message": "Fast API in Python"}


@app.post("/rawimg2img", status_code=201)
def rawimg2img(payload: Img2imgArgs):
    payload = payload.dict()

    return api.img2img(payload)


@app.post("/rawtxt2img", status_code=201)
def rawtxt2img(payload: Txt2imgArgs):
    payload = payload.dict()

    return api.txt2img(payload)


@app.post("/img2img", status_code=201)
def img2img(payload: Img2imfModel, token: str = Depends(oauth2_scheme),  db: Session = Depends(get_db)):
    loraTest = "奇怪风"
    if(payload.lora2 == loraTest):
        payload2 = To3dModel(input_img=payload.init_img)
        return comfyui(payload2, token, db)
    else:
        return reqq.test_img2img(payload, token, db)


@app.post("/txt2img", status_code=201)
def _test_txt2img(payload: Txt2imgModel, token: str = Depends(oauth2_scheme),  db: Session = Depends(get_db)):
    return reqq.test_txt2img(payload, token, db)


@app.get("/progress/{req_id}")
def progress(req_id: str, token: str = Depends(oauth2_scheme),  db: Session = Depends(get_db)):
    return reqq.get_result(req_id, token, db)


@app.get("/controlnet/model_list")
def controlnet_model_list():
    return api.controlnet_model_list()


@app.get("/controlnet/module_list")
def controlnet_module_list():
    return api.controlnet_module_list()


@app.post("/sdapi/v1/extra-single-image", status_code=201)
def extra_single_image(payload: ExtraSingleImage):
    payload = payload.dict()
    return api.extra_single_image(payload)


@app.get("/sdapi/v1/sd-models")
def sd_models():
    return api.sd_models()


@app.get("/user/me")
def read_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    return get_current_active_user(token, db)


@app.get("/items/")
#校验请求头里的Authorization，看看是不是个由Bearer ＋ 令牌组成
async def read_items(token: Annotated[str, Depends(oauth2_scheme)]):#使用str类型变量token接受路径操作
    return {"token": token}


@app.post("/token")
def login_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    return login_for_access_token(form_data, db)


@app.post("/register")
def register(account: str=Form(), password: str=Form(), name: str=Form(), db: Session = Depends(get_db)):
    return _register(account, password, name, db)


@app.post("/user/all-img")
def get_all_img(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    return get_all_images(token, db)


@app.post("/to3D")
def to3D(payload: To3dModel, token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    return generate(payload, token, db)


@app.get("/user/all-models")
def all_models(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    return get_all_models(token, db)



uvicorn.run(app=app,host="127.0.0.1",port=5001)