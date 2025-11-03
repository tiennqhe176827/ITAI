import asyncio
import base64
import os
import uuid

from fastapi import FastAPI, Form, APIRouter
from fastapi.responses import FileResponse

import soundfile as sf
from starlette.responses import JSONResponse
from starlette.websockets import WebSocket, WebSocketDisconnect

from modelTTS.inference import speak

router = APIRouter()

# @router.post("/tts")
# async def tts_endpoint(text: str = Form(...)):
#     sr, audio = speak(text)
#     output = "output.wav"
#     sf.write(output, audio, sr)
#     return FileResponse(output, media_type="audio/wav", filename="output.wav")

router = APIRouter()

@router.post("/tts")
async def tts_endpoint(text: str = Form(...)):
    try:
        sr, audio = speak(text)
        filename = f"tts_{uuid.uuid4().hex}.wav"
        sf.write(filename, audio, sr)
        return FileResponse(filename, media_type="audio/wav", filename=filename)
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)

@router.post("/tts/delete")
async def delete_tts(filename: str = Form(...)):
    if os.path.exists(filename):
        os.remove(filename)
        return {"status": "deleted"}
    return {"status": "not found"}



