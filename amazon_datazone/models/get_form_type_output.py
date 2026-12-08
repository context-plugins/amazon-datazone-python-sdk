from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_data_zone_form_types_api import StatusAmazonDataZoneFormTypesApiOrStr
from .import_model import ImportModel, ImportModelDict
from .model import Model, ModelDict


class GetFormTypeOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain in which this metadata form type exists."""

    name: str
    """The name of the metadata form type."""

    revision: str
    """The revision of the metadata form type."""

    model: Model
    """Exactly one member is set."""

    owning_project_id: Optional[str] = Field(default=UNSET, alias="owningProjectId")
    """The ID of the project that owns this metadata form type."""

    origin_domain_id: Optional[str] = Field(default=UNSET, alias="originDomainId")
    """The ID of the Amazon DataZone domain in which the metadata form type was originally created."""

    origin_project_id: Optional[str] = Field(default=UNSET, alias="originProjectId")
    """The ID of the project in which this metadata form type was originally created."""

    status: Optional[StatusAmazonDataZoneFormTypesApiOrStr] = UNSET
    """The status of the metadata form type."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when this metadata form type was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The Amazon DataZone user who created this metadata form type."""

    description: Optional[str] = UNSET
    """The description of the metadata form type."""

    imports: Optional[list[ImportModel]] = UNSET
    """The imports of the metadata form type."""


class GetFormTypeOutputDict(TypedDict):
    domain_id: str
    name: str
    revision: str
    model: ModelDict
    owning_project_id: NotRequired[str]
    origin_domain_id: NotRequired[str]
    origin_project_id: NotRequired[str]
    status: NotRequired[StatusAmazonDataZoneFormTypesApiOrStr]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    description: NotRequired[str]
    imports: NotRequired[list[ImportModelDict]]
