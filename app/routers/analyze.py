from fastapi import APIRouter, UploadFile, File

from app.services.detection import detect_face_regions
from app.services.preprocessing import load_image
from app.services.scoring import analyze_skin

router = APIRouter(prefix="/analyze", tags=["analyze"])

@router.post("/")
async def analyze_skin_image(file: UploadFile = File(...)):
    img = load_image(await file.read())

    regions = detect_face_regions(img)
    result = analyze_skin(img, regions)

    return {
        "status": "success",
        "regions": regions,
        "analysis": result
    }