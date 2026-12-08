from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .domain_unit_owner_properties import DomainUnitOwnerProperties, DomainUnitOwnerPropertiesDict


class GetDomainUnitOutput(SdkBaseModel):
    id: str
    """The ID of the domain unit."""

    domain_id: str = Field(alias="domainId")
    """The ID of the domain in which the domain unit lives."""

    name: str
    """The name of the domain unit."""

    parent_domain_unit_id: Optional[str] = Field(default=UNSET, alias="parentDomainUnitId")
    """The ID of the parent domain unit."""

    description: Optional[str] = UNSET
    """The description of the domain unit."""

    owners: list[DomainUnitOwnerProperties]
    """The owners of the domain unit."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The time stamp at which the domain unit was created."""

    last_updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="lastUpdatedAt")
    """The timestamp at which the domain unit was last updated."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user who created the domain unit."""

    last_updated_by: Optional[str] = Field(default=UNSET, alias="lastUpdatedBy")
    """The user who last updated the domain unit."""


class GetDomainUnitOutputDict(TypedDict):
    id: str
    domain_id: str
    name: str
    parent_domain_unit_id: NotRequired[str]
    description: NotRequired[str]
    owners: list[DomainUnitOwnerPropertiesDict]
    created_at: NotRequired[RFC3339DateTime]
    last_updated_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    last_updated_by: NotRequired[str]
