from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .owner_properties_output import OwnerPropertiesOutput, OwnerPropertiesOutputDict


class ListEntityOwnersOutput(SdkBaseModel):
    owners: list[OwnerPropertiesOutput]
    """The owners of the entity."""

    next_token: Optional[str] = Field(default=UNSET, alias="nextToken")
    """When the number of entities is greater than the default value for the MaxResults parameter, or if you explicitly
    specify a value for MaxResults that is less than the number of entities, the response includes a pagination token
    named NextToken. You can specify this NextToken value in a subsequent call to ListEntityOwners to list the next set
    of entities."""


class ListEntityOwnersOutputDict(TypedDict):
    owners: list[OwnerPropertiesOutputDict]
    next_token: NotRequired[str]
