from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.action_amazon_data_zone_operations_api import ActionAmazonDataZoneOperationsApiOrStr
from .enums.rule_type import RuleTypeOrStr
from .rule_detail import RuleDetail, RuleDetailDict
from .rule_scope import RuleScope, RuleScopeDict
from .rule_target import RuleTarget, RuleTargetDict


class UpdateRuleOutput(SdkBaseModel):
    identifier: str
    """The ID of the rule."""

    revision: str
    """The revision of the rule."""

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

    description: Optional[str] = UNSET
    """The description of the rule."""

    created_at: RFC3339DateTime = Field(alias="createdAt")
    """The timestamp at which the rule was created."""

    updated_at: RFC3339DateTime = Field(alias="updatedAt")
    """The timestamp at which the rule was last updated."""

    created_by: str = Field(alias="createdBy")
    """The user who created the rule."""

    last_updated_by: str = Field(alias="lastUpdatedBy")
    """The timestamp at which the rule was last updated."""


class UpdateRuleOutputDict(TypedDict):
    identifier: str
    revision: str
    name: str
    rule_type: RuleTypeOrStr
    target: RuleTargetDict
    action: ActionAmazonDataZoneOperationsApiOrStr
    scope: RuleScopeDict
    detail: RuleDetailDict
    description: NotRequired[str]
    created_at: RFC3339DateTime
    updated_at: RFC3339DateTime
    created_by: str
    last_updated_by: str
