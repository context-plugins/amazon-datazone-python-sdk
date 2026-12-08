from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .accept_choice import AcceptChoice, AcceptChoiceDict
from .accept_rule import AcceptRule, AcceptRuleDict


class V2DomainsAssetsAcceptPredictionsRequest(SdkBaseModel):
    accept_rule: Optional[AcceptRule] = Field(default=UNSET, alias="acceptRule")
    accept_choices: Optional[list[AcceptChoice]] = Field(default=UNSET, alias="acceptChoices")
    """Specifies the prediction (aka, the automatically generated piece of metadata) and the target (for example, a
    column name) that can be accepted."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated
    if not provided."""


class V2DomainsAssetsAcceptPredictionsRequestDict(TypedDict):
    accept_rule: NotRequired[AcceptRuleDict]
    accept_choices: NotRequired[list[AcceptChoiceDict]]
    client_token: NotRequired[str]
