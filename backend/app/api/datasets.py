
from fastapi import APIRouter, UploadFile, File, HTTPException
import pandas as pd
from io import BytesIO

from backend.app.analytics.profiler import profile_dataset


router = APIRouter(
    prefix="/datasets",
    tags=["Dataset Analysis"]
)


@router.post("/profile")
async def upload_dataset(file: UploadFile = File(...)):

    # Validate file extension
    allowed_extensions = [".csv", ".xlsx"]

    filename = (file.filename or "").lower()

    if not any(filename.endswith(ext) for ext in allowed_extensions):
        raise HTTPException(
            status_code=400,
            detail="Only CSV and Excel files are supported."
        )

    try:
        contents = await file.read()

        if not contents:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty."
            )

        if len(contents) > 10 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="File size must not exceed 10 MB."
            )

        file_buffer = BytesIO(contents)

        if filename.endswith(".csv"):
            df = pd.read_csv(file_buffer)

        else:
            df = pd.read_excel(file_buffer)

        if df.empty:
            raise HTTPException(
                status_code=400,
                detail="Dataset contains no records."
            )

        # Analyse uploaded dataset
        profile = profile_dataset(df)

        return {
            "filename": file.filename,
            "message": "Dataset analysed successfully",
            "profile": profile
        }

    except HTTPException:
        raise

    except Exception as error:
        raise HTTPException(
            status_code=400,
            detail=f"Unable to analyse dataset: {str(error)}"
        )

