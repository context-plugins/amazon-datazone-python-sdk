from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CreateFormTypeOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain in which this metadata form type is created."""

    name: str
    """The name of this Amazon DataZone metadata form type."""

    revision: str
    """The revision of this Amazon DataZone metadata form type."""

    description: Optional[str] = UNSET
    """The description of this Amazon DataZone metadata form type."""

    owning_project_id: Optional[str] = Field(default=UNSET, alias="owningProjectId")
    """The ID of the project that owns this Amazon DataZone metadata form type."""

    origin_domain_id: Optional[str] = Field(default=UNSET, alias="originDomainId")
    """The ID of the Amazon DataZone domain in which this metadata form type was originally created."""

    origin_project_id: Optional[str] = Field(default=UNSET, alias="originProjectId")
    """The ID of the project in which this Amazon DataZone metadata form type was originally created."""


class CreateFormTypeOutputDict(TypedDict):
    domain_id: str
    name: str
    revision: str
    description: NotRequired[str]
    owning_project_id: NotRequired[str]
    origin_domain_id: NotRequired[str]
    origin_project_id: NotRequired[str]
