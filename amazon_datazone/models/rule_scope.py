from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .asset_types_for_rule import AssetTypesForRule, AssetTypesForRuleDict
from .projects_for_rule import ProjectsForRule, ProjectsForRuleDict


class RuleScope(SdkBaseModel):
    asset_type: Optional[AssetTypesForRule] = Field(default=UNSET, alias="assetType")
    data_product: Optional[bool] = Field(default=UNSET, alias="dataProduct")
    """The data product included in the rule scope."""

    project: Optional[ProjectsForRule] = UNSET


class RuleScopeDict(TypedDict):
    asset_type: NotRequired[AssetTypesForRuleDict]
    data_product: NotRequired[bool]
    project: NotRequired[ProjectsForRuleDict]
