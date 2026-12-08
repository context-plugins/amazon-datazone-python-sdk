from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .glossary_term_enforcement_detail import GlossaryTermEnforcementDetail, GlossaryTermEnforcementDetailDict
from .metadata_form_enforcement_detail import MetadataFormEnforcementDetail, MetadataFormEnforcementDetailDict


class RuleDetail(SdkBaseModel):
    """Exactly one member is set."""

    metadata_form_enforcement_detail: Optional[MetadataFormEnforcementDetail] = Field(
        default=UNSET, alias="metadataFormEnforcementDetail"
    )
    glossary_term_enforcement_detail: Optional[GlossaryTermEnforcementDetail] = Field(
        default=UNSET, alias="glossaryTermEnforcementDetail"
    )


class RuleDetailDict(TypedDict):
    metadata_form_enforcement_detail: NotRequired[MetadataFormEnforcementDetailDict]
    glossary_term_enforcement_detail: NotRequired[GlossaryTermEnforcementDetailDict]
