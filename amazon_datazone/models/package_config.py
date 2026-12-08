from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PackageConfig(SdkBaseModel):
    package_manager: Literal["UV"] = Field(default="UV", alias="packageManager")
    """The package manager for the notebook run environment. The default value is UV."""

    package_specification: Optional[str] = Field(default=UNSET, alias="packageSpecification")
    """The package specification content for the notebook run environment. The maximum length is 10240 characters."""


class PackageConfigDict(TypedDict):
    package_manager: Literal["UV"]
    package_specification: NotRequired[str]
