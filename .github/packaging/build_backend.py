from collections.abc import Mapping
from pathlib import Path
from typing import Final

import hatchling.build
from cli_package import PACKAGE_DIR, map_wheel
from hatchling.build import (
    build_sdist as build_sdist,
)
from hatchling.build import (
    get_requires_for_build_editable as get_requires_for_build_editable,
)
from hatchling.build import (
    get_requires_for_build_sdist as get_requires_for_build_sdist,
)
from hatchling.build import (
    get_requires_for_build_wheel as get_requires_for_build_wheel,
)

if hasattr(hatchling.build, "prepare_metadata_for_build_wheel"):
    prepare_metadata_for_build_wheel = hatchling.build.prepare_metadata_for_build_wheel
    prepare_metadata_for_build_editable = hatchling.build.prepare_metadata_for_build_editable


def build_wheel(
    wheel_directory: str,
    config_settings: Mapping[str, str | list[str]] | None = None,
    metadata_directory: str | None = None,
) -> str:
    filename: Final = hatchling.build.build_wheel(wheel_directory, config_settings, metadata_directory)
    map_wheel(Path(wheel_directory) / filename)
    return filename


def build_editable(
    wheel_directory: str,
    config_settings: Mapping[str, str | list[str]] | None = None,
    metadata_directory: str | None = None,
) -> str:
    filename: Final = hatchling.build.build_editable(wheel_directory, config_settings, metadata_directory)
    map_wheel(Path(wheel_directory) / filename, source=Path(__file__).resolve().parents[2] / PACKAGE_DIR)
    return filename
