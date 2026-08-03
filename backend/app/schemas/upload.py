from typing import Dict, List

from pydantic import BaseModel


class UploadResponse(BaseModel):
    workspace_id: str
    filename: str
    status: str

    rows: int
    columns: int

    column_names: List[str]

    data_types: Dict[str, str]

    missing_values: Dict[str, int]