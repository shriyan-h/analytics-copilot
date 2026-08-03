from pathlib import Path
import uuid

# backend/workspaces
WORKSPACE_DIR = Path(__file__).resolve().parents[2] / "workspaces"


def create_workspace() -> str:
    """
    Creates a unique workspace directory.

    Example:
    backend/workspaces/ws_a3f7c91d/
    """

    workspace_id = f"ws_{uuid.uuid4().hex[:8]}"

    workspace_path = WORKSPACE_DIR / workspace_id
    workspace_path.mkdir(parents=True, exist_ok=True)

    return workspace_id