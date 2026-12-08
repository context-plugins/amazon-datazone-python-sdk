from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_nvgvgb import StatusVariantNvgvgbOrStr
from .enums.usage_restriction import UsageRestrictionOrStr


class UpdateGlossaryOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon DataZone domain in which a business glossary is to be updated."""

    id: str
    """The identifier of the business glossary that is to be updated."""

    name: str
    """The name to be updated as part of the UpdateGlossary action."""

    owning_project_id: str = Field(alias="owningProjectId")
    """The identifier of the project in which to update a business glossary."""

    description: Optional[str] = UNSET
    """The description to be updated as part of the UpdateGlossary action."""

    status: Optional[StatusVariantNvgvgbOrStr] = UNSET
    """The status to be updated as part of the UpdateGlossary action."""

    usage_restrictions: Optional[list[UsageRestrictionOrStr]] = Field(default=UNSET, alias="usageRestrictions")
    """The usage restriction of the restricted glossary."""


class UpdateGlossaryOutputDict(TypedDict):
    domain_id: str
    id: str
    name: str
    owning_project_id: str
    description: NotRequired[str]
    status: NotRequired[StatusVariantNvgvgbOrStr]
    usage_restrictions: NotRequired[list[UsageRestrictionOrStr]]
