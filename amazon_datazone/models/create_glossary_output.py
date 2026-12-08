from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_amazon_data_zone_glossaries_api import StatusAmazonDataZoneGlossariesApiOrStr
from .enums.usage_restriction import UsageRestrictionOrStr


class CreateGlossaryOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the Amazon DataZone domain in which this business glossary is created."""

    id: str
    """The ID of this business glossary."""

    name: str
    """The name of this business glossary."""

    owning_project_id: str = Field(alias="owningProjectId")
    """The ID of the project that currently owns this business glossary."""

    description: Optional[str] = UNSET
    """The description of this business glossary."""

    status: Optional[StatusAmazonDataZoneGlossariesApiOrStr] = UNSET
    """The status of this business glossary."""

    usage_restrictions: Optional[list[UsageRestrictionOrStr]] = Field(default=UNSET, alias="usageRestrictions")
    """The usage restriction of the restricted glossary."""


class CreateGlossaryOutputDict(TypedDict):
    domain_id: str
    id: str
    name: str
    owning_project_id: str
    description: NotRequired[str]
    status: NotRequired[StatusAmazonDataZoneGlossariesApiOrStr]
    usage_restrictions: NotRequired[list[UsageRestrictionOrStr]]
