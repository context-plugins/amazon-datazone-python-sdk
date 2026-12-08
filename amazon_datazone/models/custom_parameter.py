from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CustomParameter(SdkBaseModel):
    key_name: str = Field(alias="keyName")
    """The key name of the parameter."""

    description: Optional[str] = UNSET
    """The description of the parameter."""

    field_type: str = Field(alias="fieldType")
    """The filed type of the parameter."""

    default_value: Optional[str] = Field(default=UNSET, alias="defaultValue")
    """The default value of the parameter."""

    is_editable: Optional[bool] = Field(default=UNSET, alias="isEditable")
    """Specifies whether the parameter is editable."""

    is_optional: Optional[bool] = Field(default=UNSET, alias="isOptional")
    """Specifies whether the custom parameter is optional."""

    is_update_supported: Optional[bool] = Field(default=UNSET, alias="isUpdateSupported")
    """Specifies whether a parameter value can be updated after creation."""


class CustomParameterDict(TypedDict):
    key_name: str
    description: NotRequired[str]
    field_type: str
    default_value: NotRequired[str]
    is_editable: NotRequired[bool]
    is_optional: NotRequired[bool]
    is_update_supported: NotRequired[bool]
