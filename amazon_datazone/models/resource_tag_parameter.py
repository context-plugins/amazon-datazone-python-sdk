from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ResourceTagParameter(SdkBaseModel):
    key: str
    """The key of the resource tag parameter of the project profile."""

    value: str
    """The value of the resource tag parameter key of the project profile."""

    is_value_editable: bool = Field(alias="isValueEditable")
    """Specifies whether the value of the resource tag parameter of the project profile is editable at the project
    level."""


class ResourceTagParameterDict(TypedDict):
    key: str
    value: str
    is_value_editable: bool
