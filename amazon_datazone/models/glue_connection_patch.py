from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .authentication_configuration_patch import AuthenticationConfigurationPatch, AuthenticationConfigurationPatchDict


class GlueConnectionPatch(SdkBaseModel):
    description: Optional[str] = UNSET
    """The description of the Amazon Web Services Glue connection patch."""

    connection_properties: Optional[dict[str, str]] = Field(default=UNSET, alias="connectionProperties")
    """The properties of the Amazon Web Services Glue connection patch."""

    authentication_configuration: Optional[AuthenticationConfigurationPatch] = Field(
        default=UNSET, alias="authenticationConfiguration"
    )


class GlueConnectionPatchDict(TypedDict):
    description: NotRequired[str]
    connection_properties: NotRequired[dict[str, str]]
    authentication_configuration: NotRequired[AuthenticationConfigurationPatchDict]
