from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.action_amazon_data_zone_operations_api import ActionAmazonDataZoneOperationsApiOrStr
from .enums.rule_type import RuleTypeOrStr
from .enums.target_type import TargetTypeOrStr
from .rule_scope import RuleScope, RuleScopeDict
from .rule_target import RuleTarget, RuleTargetDict


class RuleSummary(SdkBaseModel):
    identifier: Optional[str] = UNSET
    """The ID of the rule."""

    revision: Optional[str] = UNSET
    """The revision of the rule."""

    rule_type: Optional[RuleTypeOrStr] = Field(default=UNSET, alias="ruleType")
    """The type of the rule."""

    name: Optional[str] = UNSET
    """The name of the rule."""

    target_type: Optional[TargetTypeOrStr] = Field(default=UNSET, alias="targetType")
    """The target type of the rule."""

    target: Optional[RuleTarget] = UNSET
    """Exactly one member is set."""

    action: Optional[ActionAmazonDataZoneOperationsApiOrStr] = UNSET
    """The action of the rule."""

    scope: Optional[RuleScope] = UNSET
    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp at which the rule was last updated."""

    last_updated_by: Optional[str] = Field(default=UNSET, alias="lastUpdatedBy")
    """The timestamp at which the rule was last updated."""


class RuleSummaryDict(TypedDict):
    identifier: NotRequired[str]
    revision: NotRequired[str]
    rule_type: NotRequired[RuleTypeOrStr]
    name: NotRequired[str]
    target_type: NotRequired[TargetTypeOrStr]
    target: NotRequired[RuleTargetDict]
    action: NotRequired[ActionAmazonDataZoneOperationsApiOrStr]
    scope: NotRequired[RuleScopeDict]
    updated_at: NotRequired[RFC3339DateTime]
    last_updated_by: NotRequired[str]
