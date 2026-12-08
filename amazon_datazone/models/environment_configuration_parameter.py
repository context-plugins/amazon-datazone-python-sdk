from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class EnvironmentConfigurationParameter(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the environment configuration parameter."""

    value: Optional[str] = UNSET
    """The value of the environment configuration parameter."""

    is_editable: Optional[bool] = Field(default=UNSET, alias="isEditable")
    """Specifies whether the environment parameter is editable."""


class EnvironmentConfigurationParameterDict(TypedDict):
    name: NotRequired[str]
    value: NotRequired[str]
    is_editable: NotRequired[bool]
