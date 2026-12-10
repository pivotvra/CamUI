"""
drop-rpi web UI for CamUI: NDVI and Calibration tabs.

init(app, context) is called by plugins/drop_rpi.py with CamUI's Flask app
and {'cameras': {num: CameraObject}, 'plugin_hooks': ...}.
"""
import os
from pathlib import Path


def _is_checkout(path):
    return (path / "pyproject.toml").is_file() and (path / "src" / "drop_rpi").is_dir()


def find_repo():
    override = os.environ.get("DROP_RPI_DIR")
    if override:
        repo = Path(override).expanduser().resolve()
        if not _is_checkout(repo):
            raise RuntimeError(f"DROP_RPI_DIR is not a drop-rpi checkout: {repo}")
        return str(repo)

    repo = Path(__file__).resolve().parents[3]
    if _is_checkout(repo):
        return str(repo)
    raise RuntimeError("drop-rpi checkout not found: set DROP_RPI_DIR to its folder")


def init(app, context):
    repo = find_repo()
    from .routes import create_blueprint
    from .service import DropService

    svc = DropService(context.get("cameras", {}), os.path.join(repo, "data"), repo)
    app.register_blueprint(create_blueprint(svc))
    app.extensions["drop_rpi"] = svc

    nav = app.config.setdefault("PLUGIN_NAV", [])
    nav.extend([{"id": "drop_ndvi", "label": "NDVI", "url": "/drop/ndvi"},
                {"id": "drop_calibration", "label": "Calibration", "url": "/drop/calibration"}])
    if not app.config.get("_PLUGIN_NAV_PROCESSOR"):
        app.config["_PLUGIN_NAV_PROCESSOR"] = True

        @app.context_processor
        def plugin_nav():
            return {"plugin_nav": app.config.get("PLUGIN_NAV", [])}

    print(f"[drop-rpi] NDVI + Calibration tabs enabled (repo {repo})")
    return svc
