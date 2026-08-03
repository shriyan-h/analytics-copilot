from pathlib import Path
import shutil

from fastapi import UploadFile

from app.services.dataset_service import get_dataset_summary
from app.utils.file_utils import WORKSPACE_DIR, create_workspace


def save_uploaded_file(file: UploadFile):

    workspace_id = create_workspace()

    workspace_path = WORKSPACE_DIR / workspace_id

    file_path = workspace_path / file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    dataset_summary = get_dataset_summary(file_path)

    return workspace_id, file.filename, dataset_summary