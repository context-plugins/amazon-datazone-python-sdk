from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GlossaryTermEnforcementDetail(SdkBaseModel):
    required_glossary_term_ids: Optional[list[str]] = Field(default=UNSET, alias="requiredGlossaryTermIds")
    """The ID of the required glossary term."""


class GlossaryTermEnforcementDetailDict(TypedDict):
    required_glossary_term_ids: NotRequired[list[str]]
