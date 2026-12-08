from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .form_entry_output import FormEntryOutput, FormEntryOutputDict


class AssetTypeItem(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain where the asset type exists."""

    name: str
    """The name of the asset type."""

    revision: str
    """The revision of the asset type."""

    description: Optional[str] = UNSET
    """The description of the asset type."""

    forms_output: dict[str, FormEntryOutput] = Field(alias="formsOutput")
    """The forms included in the details of the asset type."""

    owning_project_id: str = Field(alias="owningProjectId")
    """The identifier of the Amazon DataZone project that owns the asset type."""

    origin_domain_id: Optional[str] = Field(default=UNSET, alias="originDomainId")
    """The identifier of the Amazon DataZone domain where the asset type was originally created."""

    origin_project_id: Optional[str] = Field(default=UNSET, alias="originProjectId")
    """The identifier of the Amazon DataZone project where the asset type exists."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the asset type was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The Amazon DataZone user who created the asset type."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the asset type was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The Amazon DataZone user who updated the asset type."""


class AssetTypeItemDict(TypedDict):
    domain_id: str
    name: str
    revision: str
    description: NotRequired[str]
    forms_output: dict[str, FormEntryOutputDict]
    owning_project_id: str
    origin_domain_id: NotRequired[str]
    origin_project_id: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
