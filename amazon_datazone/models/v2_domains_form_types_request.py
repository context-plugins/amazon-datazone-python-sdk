from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_v2_domains_form_types_request import StatusV2DomainsFormTypesRequestOrStr
from .model import Model, ModelDict


class V2DomainsFormTypesRequest(SdkBaseModel):
    name: str
    """The name of this Amazon DataZone metadata form type."""

    model: Model
    """Exactly one member is set."""

    owning_project_identifier: str = Field(alias="owningProjectIdentifier")
    """The ID of the Amazon DataZone project that owns this metadata form type."""

    status: Optional[StatusV2DomainsFormTypesRequestOrStr] = UNSET
    """The status of this Amazon DataZone metadata form type."""

    description: Optional[str] = UNSET
    """The description of this Amazon DataZone metadata form type."""


class V2DomainsFormTypesRequestDict(TypedDict):
    name: str
    model: ModelDict
    owning_project_identifier: str
    status: NotRequired[StatusV2DomainsFormTypesRequestOrStr]
    description: NotRequired[str]
