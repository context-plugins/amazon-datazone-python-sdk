from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .rule_detail import RuleDetail, RuleDetailDict
from .rule_scope import RuleScope, RuleScopeDict


class V2DomainsRulesRequestUpdateRule(SdkBaseModel):
    name: Optional[str] = UNSET
    """The name of the rule."""

    description: Optional[str] = UNSET
    """The description of the rule."""

    scope: Optional[RuleScope] = UNSET
    detail: Optional[RuleDetail] = UNSET
    """Exactly one member is set."""

    include_child_domain_units: Optional[bool] = Field(default=UNSET, alias="includeChildDomainUnits")
    """Specifies whether to update this rule in the child domain units."""


class V2DomainsRulesRequestUpdateRuleDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    scope: NotRequired[RuleScopeDict]
    detail: NotRequired[RuleDetailDict]
    include_child_domain_units: NotRequired[bool]
