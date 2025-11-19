import shutil

import cv2
from fastapi import FastAPI, File, Form, UploadFile
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from .processing import extract_and_enhance_signature


app = FastAPI()


@app.post("/api/enhance")
async def enhance_image_api(
    image: UploadFile = File(...),
    x: int = Form(...),
    y: int = Form(...),
    width: int = Form(...),
    height: int = Form(...),
    rotation: float = Form(0.0)
):
    temp_path = f"temp_{image.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(image.file, buffer)

    # Crop and rotate the image
    img = cv2.imread(temp_path)

    # Cropping
    cropped_img = img[y:y + height, x:x + width]

    # Rotation
    if rotation != 0:
        center = (cropped_img.shape[1] // 2, cropped_img.shape[0] // 2)
        rotation_matrix = cv2.getRotationMatrix2D(center, rotation, 1.0)
        cropped_img = cv2.warpAffine(
            cropped_img, rotation_matrix, (cropped_img.shape[1], cropped_img.shape[0]),
            borderMode=cv2.BORDER_CONSTANT, borderValue=(255, 255, 255)
        )

    processed_path = f"enhanced_{image.filename}"
    cv2.imwrite("temp_for_processing.png", cropped_img)

    extract_and_enhance_signature("temp_for_processing.png", processed_path)

    return FileResponse(processed_path)


app.mount("/", StaticFiles(directory="frontend/build", html=True), name="static")
