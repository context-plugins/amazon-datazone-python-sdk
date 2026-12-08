from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .attribute_input import AttributeInput, AttributeInputDict


class V2DomainsEntitiesEntityIdentifierAttributesMetadataRequest(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated
    if not provided."""

    attributes: list[AttributeInput]
    """The attributes of the metadata."""


class V2DomainsEntitiesEntityIdentifierAttributesMetadataRequestDict(TypedDict):
    client_token: NotRequired[str]
    attributes: list[AttributeInputDict]
