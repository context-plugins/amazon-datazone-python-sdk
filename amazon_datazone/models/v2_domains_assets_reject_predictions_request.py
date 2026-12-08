from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .reject_choice import RejectChoice, RejectChoiceDict
from .reject_rule import RejectRule, RejectRuleDict


class V2DomainsAssetsRejectPredictionsRequest(SdkBaseModel):
    reject_rule: Optional[RejectRule] = Field(default=UNSET, alias="rejectRule")
    reject_choices: Optional[list[RejectChoice]] = Field(default=UNSET, alias="rejectChoices")
    """Specifies the prediction (aka, the automatically generated piece of metadata) and the target (for example, a
    column name) that can be rejected."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsAssetsRejectPredictionsRequestDict(TypedDict):
    reject_rule: NotRequired[RejectRuleDict]
    reject_choices: NotRequired[list[RejectChoiceDict]]
    client_token: NotRequired[str]
