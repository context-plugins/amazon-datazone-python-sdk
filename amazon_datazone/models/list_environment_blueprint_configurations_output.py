from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .environment_blueprint_configuration_item import (
    EnvironmentBlueprintConfigurationItem,
    EnvironmentBlueprintConfigurationItemDict,
)


class ListEnvironmentBlueprintConfigurationsOutput(SdkBaseModel):
    items: Optional[list[EnvironmentBlueprintConfigurationItem]] = UNSET
    """The results of the ListEnvironmentBlueprintConfigurations action."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of blueprint configurations is greater than the default value for the MaxResults parameter, or if
    you explicitly specify a value for MaxResults that is less than the number of configurations, the response includes
    a pagination token named NextToken. You can specify this NextToken value in a subsequent call to
    ListEnvironmentBlueprintConfigurations to list the next set of configurations."""


class ListEnvironmentBlueprintConfigurationsOutputDict(TypedDict):
    items: NotRequired[list[EnvironmentBlueprintConfigurationItemDict]]
    next_token: NotRequired[str]
