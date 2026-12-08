from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.action_amazon_data_zone_operations_api import ActionAmazonDataZoneOperationsApiOrStr
from .enums.rule_type import RuleTypeOrStr
from .enums.target_type import TargetTypeOrStr
from .rule_detail import RuleDetail, RuleDetailDict
from .rule_scope import RuleScope, RuleScopeDict
from .rule_target import RuleTarget, RuleTargetDict


class CreateRuleOutput(SdkBaseModel):
    identifier: str
    """The ID of the rule."""

    name: str
    """The name of the rule."""

    rule_type: RuleTypeOrStr = Field(alias="ruleType")
    """The type of the rule."""

    target: RuleTarget
    """Exactly one member is set."""

    action: ActionAmazonDataZoneOperationsApiOrStr
    """The action of the rule."""

    scope: RuleScope
    detail: RuleDetail
    """Exactly one member is set."""

    target_type: Optional[TargetTypeOrStr] = Field(default=UNSET, alias="targetType")
    """The target type of the rule."""

    description: Optional[str] = UNSET
    """The description of the rule."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp at which the rule is created."""

    created_by: str = Field(alias="createdBy")
    """The user who creates the rule."""


class CreateRuleOutputDict(TypedDict):
    identifier: str
    name: str
    rule_type: RuleTypeOrStr
    target: RuleTargetDict
    action: ActionAmazonDataZoneOperationsApiOrStr
    scope: RuleScopeDict
    detail: RuleDetailDict
    target_type: NotRequired[TargetTypeOrStr]
    description: NotRequired[str]
    created_at: RFC3339DateTime
    created_by: str
