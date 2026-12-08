from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_product_item import DataProductItem, DataProductItemDict
from .form_input import FormInput, FormInputDict


class V2DomainsDataProductsRevisionsRequest(SdkBaseModel):
    name: str
    """The name of the data product revision."""

    description: Optional[str] = UNSET
    """The description of the data product revision."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms of the data product revision."""

    items: Optional[list[DataProductItem]] = UNSET
    """The data assets of the data product revision."""

    forms_input: Optional[list[FormInput]] = Field(default=UNSET, alias="formsInput")
    """The metadata forms of the data product revision."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsDataProductsRevisionsRequestDict(TypedDict):
    name: str
    description: NotRequired[str]
    glossary_terms: NotRequired[list[str]]
    items: NotRequired[list[DataProductItemDict]]
    forms_input: NotRequired[list[FormInputDict]]
    client_token: NotRequired[str]
