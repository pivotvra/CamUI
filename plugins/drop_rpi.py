"""
CamUI plugin: drop-rpi NDVI and calibration tabs.

The code lives in plugins/drop_webui/. It needs the drop-rpi core installed
in the CamUI Python environment and the matching checkout (found as the
folder containing CamUI/, or via the DROP_RPI_DIR environment variable).
"""
import os
import sys
from importlib.util import module_from_spec, spec_from_file_location

HERE = os.path.dirname(os.path.abspath(__file__))


def load_drop_webui():
    package_dir = os.path.join(HERE, "drop_webui")
    init_path = os.path.join(package_dir, "__init__.py")
    existing = sys.modules.get("drop_webui")
    if existing is not None and getattr(existing, "__file__", None) \
            and os.path.realpath(existing.__file__) == os.path.realpath(init_path):
        return existing

    spec = spec_from_file_location(
        "drop_webui",
        init_path,
        submodule_search_locations=[package_dir],
    )
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load drop_webui from {package_dir}")
    module = module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def init_plugin(app, context=None):
    try:
        load_drop_webui().init(app, context or {})
    except ModuleNotFoundError as exc:
        if exc.name == "drop_rpi" or (exc.name and exc.name.startswith("drop_rpi.")):
            raise RuntimeError(
                "The drop-rpi core package is missing from this CamUI environment. "
                "Install it with the environment's Python using "
                "`python -m pip install -e <drop-rpi-checkout>` and set DROP_RPI_DIR "
                "if the checkout is outside CamUI."
            ) from exc
        raise
