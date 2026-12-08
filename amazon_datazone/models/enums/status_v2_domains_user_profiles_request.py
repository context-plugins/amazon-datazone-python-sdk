from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusV2DomainsUserProfilesRequest(str, Enum):
    """The status of the user profile that are to be updated."""

    ASSIGNED = "ASSIGNED"
    NOT_ASSIGNED = "NOT_ASSIGNED"
    ACTIVATED = "ACTIVATED"
    DEACTIVATED = "DEACTIVATED"

    __str__ = str.__str__


StatusV2DomainsUserProfilesRequestOrStr: TypeAlias = Annotated[
    StatusV2DomainsUserProfilesRequest | str, open_enum_validator(StatusV2DomainsUserProfilesRequest)
]
