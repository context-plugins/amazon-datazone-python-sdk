from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule import RuleOrStr


class AcceptRule(SdkBaseModel):
    rule: Optional[RuleOrStr] = UNSET
    """Specifies whether you want to accept the top prediction for all targets or none."""

    threshold: Optional[float] = UNSET
    """The confidence score that specifies the condition at which a prediction can be accepted."""


class AcceptRuleDict(TypedDict):
    rule: NotRequired[RuleOrStr]
    threshold: NotRequired[float]
