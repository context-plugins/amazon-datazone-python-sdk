from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_form_type_data import StatusFormTypeDataOrStr
from .import_model import ImportModel, ImportModelDict
from .model import Model, ModelDict


class FormTypeData(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which the form type exists."""

    name: str
    """The name of the form type."""

    revision: str
    """The revision of the form type."""

    model: Optional[Model] = UNSET
    """Exactly one member is set."""

    status: Optional[StatusFormTypeDataOrStr] = UNSET
    """The status of the form type."""

    owning_project_id: Optional[str] = Field(default=UNSET, alias="owningProjectId")
    """The identifier of the project that owns the form type."""

    origin_domain_id: Optional[str] = Field(default=UNSET, alias="originDomainId")
    """The identifier of the Amazon DataZone domain in which the form type was originally created."""

    origin_project_id: Optional[str] = Field(default=UNSET, alias="originProjectId")
    """The identifier of the project in which the form type was originally created."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the metadata form type was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The Amazon DataZone user who created teh metadata form type."""

    description: Optional[str] = UNSET
    """The description of the metadata form type."""

    imports: Optional[list[ImportModel]] = UNSET
    """The imports specified in the form type."""


class FormTypeDataDict(TypedDict):
    domain_id: str
    name: str
    revision: str
    model: NotRequired[ModelDict]
    status: NotRequired[StatusFormTypeDataOrStr]
    owning_project_id: NotRequired[str]
    origin_domain_id: NotRequired[str]
    origin_project_id: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    description: NotRequired[str]
    imports: NotRequired[list[ImportModelDict]]
