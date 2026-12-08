from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_configuration_patch import AuthenticationConfigurationPatch, AuthenticationConfigurationPatchDict


class ConnectivityPropertiesPatch(SdkBaseModel):
    description: Optional[str] = UNSET
    """A description of the connectivity properties update."""

    connection_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="connectionProperties")
    """The connection properties to update."""

    authentication_configuration: Optional[AuthenticationConfigurationPatch] = Field(
        default=UNSET, alias="authenticationConfiguration"
    )


class ConnectivityPropertiesPatchDict(TypedDict):
    description: NotRequired[str]
    connection_properties: NotRequired[dict[str, str]]
    authentication_configuration: NotRequired[AuthenticationConfigurationPatchDict]
