from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.action_amazon_data_zone_operations_api import ActionAmazonDataZoneOperationsApiOrStr
from .rule_detail import RuleDetail, RuleDetailDict
from .rule_scope import RuleScope, RuleScopeDict
from .rule_target import RuleTarget, RuleTargetDict


class V2DomainsRulesRequest(SdkBaseModel):
    name: str
    """The name of the rule."""

    target: RuleTarget
    """Exactly one member is set."""

    action: ActionAmazonDataZoneOperationsApiOrStr
    """The action of the rule."""

    scope: RuleScope
    detail: RuleDetail
    """Exactly one member is set."""

    description: Optional[str] = UNSET
    """The description of the rule."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier that is provided to ensure the idempotency of the request."""


class V2DomainsRulesRequestDict(TypedDict):
    name: str
    target: RuleTargetDict
    action: ActionAmazonDataZoneOperationsApiOrStr
    scope: RuleScopeDict
    detail: RuleDetailDict
    description: NotRequired[str]
    client_token: NotRequired[str]
