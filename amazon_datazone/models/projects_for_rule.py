from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.selection_mode_projects_for_rule import SelectionModeProjectsForRuleOrStr


class ProjectsForRule(SdkBaseModel):
    selection_mode: SelectionModeProjectsForRuleOrStr = Field(alias="selectionMode")
    """The selection mode of the rule."""

    specific_projects: Optional[list[str]] = Field(default=UNSET, alias="specificProjects")
    """The specific projects in which the rule is created."""


class ProjectsForRuleDict(TypedDict):
    selection_mode: SelectionModeProjectsForRuleOrStr
    specific_projects: NotRequired[list[str]]
