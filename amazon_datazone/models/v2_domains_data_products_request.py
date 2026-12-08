from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_product_item import DataProductItem, DataProductItemDict
from .form_input import FormInput, FormInputDict


class V2DomainsDataProductsRequest(SdkBaseModel):
    name: str
    """The name of the data product."""

    owning_project_identifier: str = Field(alias="owningProjectIdentifier")
    """The ID of the owning project of the data product."""

    description: Optional[str] = UNSET
    """The description of the data product."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms of the data product."""

    forms_input: Optional[list[FormInput]] = Field(default=UNSET, alias="formsInput")
    """The metadata forms of the data product."""

    items: Optional[list[DataProductItem]] = UNSET
    """The data assets of the data product."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsDataProductsRequestDict(TypedDict):
    name: str
    owning_project_identifier: str
    description: NotRequired[str]
    glossary_terms: NotRequired[list[str]]
    forms_input: NotRequired[list[FormInputDict]]
    items: NotRequired[list[DataProductItemDict]]
    client_token: NotRequired[str]
