"""Central validated runtime-path configuration for TL AI SYSTEM."""

from __future__ import annotations

import json
import os
from functools import lru_cache
from typing import Dict, List, Optional

PROD_ROOT = os.path.realpath(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
DEFAULT_CONFIG_PATH = os.path.join(PROD_ROOT, "config", "runtime_paths.json")


class RuntimePathError(RuntimeError):
    """Raised when a configured runtime path is invalid, missing, or escapes project root."""


class RuntimePathsConfig:
    """Loads, resolves, confines, and validates runtime interpreter/model/binary paths."""

    def __init__(
        self,
        config_path: str = DEFAULT_CONFIG_PATH,
        prod_root: str = PROD_ROOT,
    ) -> None:
        self.prod_root = os.path.realpath(prod_root)
        self.config_path = os.path.realpath(config_path)
        if not os.path.isfile(self.config_path):
            raise RuntimePathError(f"Runtime paths config not found: {self.config_path}")

        with open(self.config_path, "r", encoding="utf-8") as f:
            raw = json.load(f)

        if not isinstance(raw, dict) or not isinstance(raw.get("paths"), dict):
            raise RuntimePathError(f"Invalid runtime paths config format: {self.config_path}")

        rel_root = str(raw.get("project_root_relative_to_prod", "../.."))
        self.project_root = os.path.realpath(os.path.join(self.prod_root, rel_root))
        self.directory_keys = set(str(k) for k in raw.get("directories", []))
        self._resolved: Dict[str, str] = {}

        for key, val in raw["paths"].items():
            if not isinstance(val, str) or not val.strip():
                raise RuntimePathError(f"Runtime path '{key}' must be a non-empty string")
            candidate = val if os.path.isabs(val) else os.path.join(self.prod_root, val)
            resolved = os.path.realpath(candidate)
            if not self._is_within_root(resolved, self.project_root):
                raise RuntimePathError(
                    f"Runtime path '{key}' escapes permitted project root ({self.project_root}): {resolved}"
                )
            self._resolved[str(key)] = resolved

    @staticmethod
    def _is_within_root(target: str, root: str) -> bool:
        try:
            common = os.path.commonpath([os.path.normcase(target), os.path.normcase(root)])
            return common == os.path.normcase(root)
        except ValueError:
            return False

    def get(self, key: str) -> str:
        if key not in self._resolved:
            raise RuntimePathError(f"Unknown runtime path key '{key}' in {self.config_path}")
        return self._resolved[key]

    def require_file(self, key: str) -> str:
        p = self.get(key)
        if not os.path.isfile(p):
            raise FileNotFoundError(f"Configured runtime file '{key}' missing: {p}")
        return p

    def require_dir(self, key: str) -> str:
        p = self.get(key)
        if not os.path.isdir(p):
            raise FileNotFoundError(f"Configured runtime directory '{key}' missing: {p}")
        return p

    def require_resource(self, key: str) -> str:
        if key in self.directory_keys:
            return self.require_dir(key)
        return self.require_file(key)

    def validate_all(self) -> Dict[str, bool]:
        status: Dict[str, bool] = {}
        for key in self._resolved:
            p = self._resolved[key]
            status[key] = os.path.isdir(p) if key in self.directory_keys else os.path.isfile(p)
        return status

    def missing_resources(self) -> List[str]:
        return [k for k, ok in self.validate_all().items() if not ok]


@lru_cache(maxsize=4)
def get_runtime_paths(config_path: Optional[str] = None) -> RuntimePathsConfig:
    cfg_path = config_path or os.environ.get("TL_AI_RUNTIME_PATHS_JSON") or DEFAULT_CONFIG_PATH
    return RuntimePathsConfig(config_path=cfg_path)
