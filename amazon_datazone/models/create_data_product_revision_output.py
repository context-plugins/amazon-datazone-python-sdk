from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_product_item import DataProductItem, DataProductItemDict
from .enums.status_amazon_data_zone_revisions_api import StatusAmazonDataZoneRevisionsApiOrStr
from .form_output import FormOutput, FormOutputDict


class CreateDataProductRevisionOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the domain where data product revision is created."""

    id: str
    """The ID of the data product revision."""

    revision: str
    """The revision of the data product revision."""

    owning_project_id: str = Field(alias="owningProjectId")
    """The ID of the owning project of the data product revision."""

    name: str
    """The name of the data product revision."""

    status: StatusAmazonDataZoneRevisionsApiOrStr
    """The status of the data product revision."""

    description: Optional[str] = UNSET
    """The description of the data product revision."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms of the data product revision."""

    items: Optional[list[DataProductItem]] = UNSET
    """The data assets of the data product revision."""

    forms_output: Optional[list[FormOutput]] = Field(default=UNSET, alias="formsOutput")
    """The metadata forms of the data product revision."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp at which the data product revision is created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user who created the data product revision."""

    first_revision_created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="firstRevisionCreatedAt")
    """The timestamp at which the first revision of the data product is created."""

    first_revision_created_by: Optional[str] = Field(default=UNSET, alias="firstRevisionCreatedBy")
    """The user who created the first revision of the data product."""


class CreateDataProductRevisionOutputDict(TypedDict):
    domain_id: str
    id: str
    revision: str
    owning_project_id: str
    name: str
    status: StatusAmazonDataZoneRevisionsApiOrStr
    description: NotRequired[str]
    glossary_terms: NotRequired[list[str]]
    items: NotRequired[list[DataProductItemDict]]
    forms_output: NotRequired[list[FormOutputDict]]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    first_revision_created_at: NotRequired[RFC3339DateTime]
    first_revision_created_by: NotRequired[str]
