from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_data_zone_glossaries_api import StatusAmazonDataZoneGlossariesApiOrStr
from .enums.usage_restriction import UsageRestrictionOrStr


class V2DomainsGlossariesRequest(SdkBaseModel):
    name: str
    """The name of this business glossary."""

    owning_project_identifier: str = Field(alias="owningProjectIdentifier")
    """The ID of the project that currently owns business glossary."""

    description: Optional[str] = UNSET
    """The description of this business glossary."""

    status: Optional[StatusAmazonDataZoneGlossariesApiOrStr] = UNSET
    """The status of this business glossary."""

    usage_restrictions: Optional[list[UsageRestrictionOrStr]] = Field(default=UNSET, alias="usageRestrictions")
    """The usage restriction of the restricted glossary."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsGlossariesRequestDict(TypedDict):
    name: str
    owning_project_identifier: str
    description: NotRequired[str]
    status: NotRequired[StatusAmazonDataZoneGlossariesApiOrStr]
    usage_restrictions: NotRequired[list[UsageRestrictionOrStr]]
    client_token: NotRequired[str]
