"""Simple health check helper for ADF workspace."""


def check_workspace(path):
    import os
    files = os.listdir(path)
    return {"path": path, "file_count": len(files), "exists": os.path.exists(path)}
