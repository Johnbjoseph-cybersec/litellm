"""LiteLLM Rust bridge package."""

import sys
from importlib import import_module
from importlib.metadata import PackageNotFoundError, version
from typing import TYPE_CHECKING, Final

from litellm.rust_bridge.configuration import rust

_RUNTIME_VERSION: Final = "0.1.0"
_INSTALL: Final = f"pip install litellm-runtime=={_RUNTIME_VERSION}"

if TYPE_CHECKING:
    from . import _rust as _rust
else:
    try:
        _installed: Final = version("litellm-runtime")
    except PackageNotFoundError as exc:
        raise ImportError(f"Missing LiteLLM runtime. Run '{_INSTALL}'.") from exc

    if _installed != _RUNTIME_VERSION:
        raise ImportError(f"Incompatible litellm-runtime {_installed}. Run '{_INSTALL}'.")

    _rust: Final = import_module("litellm_runtime._rust")
    sys.modules[f"{__name__}._rust"] = _rust

__all__ = ["rust"]
