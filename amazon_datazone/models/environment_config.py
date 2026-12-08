from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .package_config import PackageConfig, PackageConfigDict


class EnvironmentConfig(SdkBaseModel):
    image_version: Optional[str] = Field(default=UNSET, alias="imageVersion")
    """The image version for the notebook run environment."""

    package_config: Optional[PackageConfig] = Field(default=UNSET, alias="packageConfig")


class EnvironmentConfigDict(TypedDict):
    image_version: NotRequired[str]
    package_config: NotRequired[PackageConfigDict]
