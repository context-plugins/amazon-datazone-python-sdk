from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .form_entry_output import FormEntryOutput, FormEntryOutputDict


class CreateAssetTypeOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain in which the asset type was created."""

    name: str
    """The name of the asset type."""

    revision: str
    """The revision of the custom asset type."""

    description: Optional[str] = UNSET
    """The description of the custom asset type."""

    forms_output: dict[str, FormEntryOutput] = Field(alias="formsOutput")
    """The metadata forms that are attached to the asset type."""

    owning_project_id: Optional[str] = Field(default=UNSET, alias="owningProjectId")
    """The ID of the Amazon DataZone project that currently owns this asset type."""

    origin_domain_id: Optional[str] = Field(default=UNSET, alias="originDomainId")
    """The ID of the Amazon DataZone domain where the asset type was originally created."""

    origin_project_id: Optional[str] = Field(default=UNSET, alias="originProjectId")
    """The ID of the Amazon DataZone project where the asset type was originally created."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the asset type is to be created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The Amazon DataZone user who creates this custom asset type."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the custom type was created."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The Amazon DataZone user that created the custom asset type."""


class CreateAssetTypeOutputDict(TypedDict):
    domain_id: str
    name: str
    revision: str
    description: NotRequired[str]
    forms_output: dict[str, FormEntryOutputDict]
    owning_project_id: NotRequired[str]
    origin_domain_id: NotRequired[str]
    origin_project_id: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
