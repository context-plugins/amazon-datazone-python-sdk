from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_reject_rule import RuleRejectRuleOrStr


class RejectRule(SdkBaseModel):
    rule: Optional[RuleRejectRuleOrStr] = UNSET
    """Specifies whether you want to reject the top prediction for all targets or none."""

    threshold: Optional[float] = UNSET
    """The confidence score that specifies the condition at which a prediction can be rejected."""


class RejectRuleDict(TypedDict):
    rule: NotRequired[RuleRejectRuleOrStr]
    threshold: NotRequired[float]
