from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .data_product_item import DataProductItem, DataProductItemDict
from .enums.status_amazon_data_zone_data_products_api import StatusAmazonDataZoneDataProductsApiOrStr
from .form_output import FormOutput, FormOutputDict


class CreateDataProductOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the domain where the data product lives."""

    id: str
    """The ID of the data product."""

    revision: str
    """The revision of the data product."""

    owning_project_id: str = Field(alias="owningProjectId")
    """The ID of the owning project of the data product."""

    name: str
    """The name of the data product."""

    status: StatusAmazonDataZoneDataProductsApiOrStr
    """The status of the data product."""

    description: Optional[str] = UNSET
    """The description of the data product."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms of the data product."""

    items: Optional[list[DataProductItem]] = UNSET
    """The data assets of the data product."""

    forms_output: Optional[list[FormOutput]] = Field(default=UNSET, alias="formsOutput")
    """The metadata forms of the data product."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp at which the data product was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user who created the data product."""

    first_revision_created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="firstRevisionCreatedAt")
    """The timestamp at which the first revision of the data product was created."""

    first_revision_created_by: Optional[str] = Field(default=UNSET, alias="firstRevisionCreatedBy")
    """The user who created the first revision of the data product."""


class CreateDataProductOutputDict(TypedDict):
    domain_id: str
    id: str
    revision: str
    owning_project_id: str
    name: str
    status: StatusAmazonDataZoneDataProductsApiOrStr
    description: NotRequired[str]
    glossary_terms: NotRequired[list[str]]
    items: NotRequired[list[DataProductItemDict]]
    forms_output: NotRequired[list[FormOutputDict]]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    first_revision_created_at: NotRequired[RFC3339DateTime]
    first_revision_created_by: NotRequired[str]
