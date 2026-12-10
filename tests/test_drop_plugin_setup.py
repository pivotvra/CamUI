import importlib.util
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

from flask import Flask


CAMUI = Path(__file__).resolve().parents[1]
PLUGIN_DIR = CAMUI / "plugins"
DROP_WEBUI = PLUGIN_DIR / "drop_webui"


def load_module(name, path, package=False):
    existing = sys.modules.get(name)
    if package and existing is not None and getattr(existing, "__file__", None) \
            and Path(existing.__file__).resolve() == path.resolve():
        return existing
    kwargs = {"submodule_search_locations": [str(path.parent)]} if package else {}
    spec = importlib.util.spec_from_file_location(name, path, **kwargs)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot load {name} from {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


class PluginSetupTests(unittest.TestCase):
    def test_plugin_loads_core_and_registers_routes(self):
        plugin = load_module("drop_rpi_plugin", PLUGIN_DIR / "drop_rpi.py")

        with tempfile.TemporaryDirectory() as temp_dir:
            checkout = Path(temp_dir)
            (checkout / "pyproject.toml").touch()
            (checkout / "src" / "drop_rpi").mkdir(parents=True)
            app = Flask(__name__)
            original_sys_path = sys.path.copy()
            with patch.dict(os.environ, {"DROP_RPI_DIR": str(checkout)}):
                plugin.init_plugin(app, {"cameras": {}})

        routes = {rule.rule for rule in app.url_map.iter_rules()}
        self.assertIn("/drop/ndvi", routes)
        self.assertIn("/drop/calibration", routes)
        self.assertIn("drop_rpi", app.extensions)
        self.assertEqual(sys.path, original_sys_path)

    def test_missing_core_reports_actionable_install_instructions(self):
        drop_webui = load_module("drop_webui", DROP_WEBUI / "__init__.py", package=True)
        plugin = load_module("drop_rpi_plugin", PLUGIN_DIR / "drop_rpi.py")

        missing_core = ModuleNotFoundError("No module named 'drop_rpi'", name="drop_rpi")
        with patch.object(plugin, "load_drop_webui", return_value=drop_webui), \
                patch.object(drop_webui, "init", side_effect=missing_core):
            with self.assertRaisesRegex(RuntimeError, "pip install -e"):
                plugin.init_plugin(object(), {})


if __name__ == "__main__":
    unittest.main()
