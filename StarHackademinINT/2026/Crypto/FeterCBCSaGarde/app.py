from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
import os
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad

key = os.urandom(16)
FLAG = os.getenv("FLAG", "Star{FakeFlag}")

def chiffrer(pt):
    iv = os.urandom(16)
    cipher = AES.new(key, mode=AES.MODE_CBC, iv=iv)
    ct = cipher.encrypt(pad(pt.encode(), 16))
    return iv.hex() + "-" + ct.hex()

def dechiffrer(payload):
    p = payload.split("-")
    iv, ct = bytes.fromhex(p[0]), bytes.fromhex(p[1])
    cipher = AES.new(key, mode=AES.MODE_CBC, iv=iv)
    pt = unpad(cipher.decrypt(ct), 16).decode()
    return pt

app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)

class creds(BaseModel):
    pseudo: str

app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

@app.get("/")
async def root(request: Request):
    id = request.cookies.get("id")
    if not id:
        redirect_url = request.url_for('log')
        return RedirectResponse(redirect_url, status_code=status.HTTP_303_SEE_OTHER)
    try:
        pt = dechiffrer(id)
    except:
        return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST, content={"reponse": "Villain garçon >:("})
    if pt == "admin":
        return templates.TemplateResponse(request, "main.html", {"title": "La Festa", "pseudo": pt, "flag": FLAG})
    return templates.TemplateResponse(request, "main.html", {"title": "La Festa", "pseudo": pt})

@app.get("/login/")
async def log(request: Request):
    return templates.TemplateResponse(request, "login.html", {"title": "Connexion"})

@app.post("/api/login/")
async def login(cred: creds):
    pseudo = cred.pseudo
    if len(pseudo) == 5:
        return JSONResponse(status_code=status.HTTP_400_BAD_REQUEST, content={"reponse": "Le pseudo ne peut pas être de longueur 5, comme ça je sais que t'es pas admin"})
    response = JSONResponse(status_code=status.HTTP_200_OK, content={"reponse": "connexion..."})
    ct = chiffrer(pseudo)
    response.set_cookie(key="id", value=ct)
    return response