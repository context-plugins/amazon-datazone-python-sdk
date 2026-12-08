from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_nvgvgb import StatusVariantNvgvgbOrStr


class V2DomainsGlossariesRequestUpdateGlossary(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name to be updated as part of the UpdateGlossary action."""

    description: Optional[str] = UNSET
    """The description to be updated as part of the UpdateGlossary action."""

    status: Optional[StatusVariantNvgvgbOrStr] = UNSET
    """The status to be updated as part of the UpdateGlossary action."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsGlossariesRequestUpdateGlossaryDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[StatusVariantNvgvgbOrStr]
    client_token: NotRequired[str]
