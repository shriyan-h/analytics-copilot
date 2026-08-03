from fastapi import APIRouter, File, HTTPException, UploadFile

from app.schemas.upload import UploadResponse
from app.services.upload_service import save_uploaded_file

router = APIRouter(prefix="/upload", tags=["Upload"])


@router.post("/", response_model=UploadResponse)
async def upload_csv(file: UploadFile = File(...)):

    if not file.filename.endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are allowed."
        )

    workspace_id, filename, summary = save_uploaded_file(file)

    return UploadResponse(
        workspace_id=workspace_id,
        filename=filename,
        status="uploaded",
        rows=summary["rows"],
        columns=summary["columns"],
        column_names=summary["column_names"],
        data_types=summary["data_types"],
        missing_values=summary["missing_values"],
    )