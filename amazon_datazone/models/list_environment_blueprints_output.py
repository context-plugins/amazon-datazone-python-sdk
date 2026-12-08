from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_blueprint_summary import EnvironmentBlueprintSummary, EnvironmentBlueprintSummaryDict


class ListEnvironmentBlueprintsOutput(SdkBaseModel):
    items: list[EnvironmentBlueprintSummary]
    """The results of the ListEnvironmentBlueprints action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of blueprints in the environment is greater than the default value for the MaxResults parameter,
    or if you explicitly specify a value for MaxResults that is less than the number of blueprints in the environment,
    the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call
    to ListEnvironmentBlueprintsto list the next set of blueprints."""


class ListEnvironmentBlueprintsOutputDict(TypedDict):
    items: list[EnvironmentBlueprintSummaryDict]
    next_token: NotRequired[str]
