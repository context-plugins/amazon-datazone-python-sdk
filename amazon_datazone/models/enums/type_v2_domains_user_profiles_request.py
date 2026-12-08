from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeV2DomainsUserProfilesRequest(str, Enum):
    """The type of the user profile that are to be updated."""

    IAM = "IAM"
    SSO = "SSO"

    __str__ = str.__str__


TypeV2DomainsUserProfilesRequestOrStr: TypeAlias = Annotated[
    TypeV2DomainsUserProfilesRequest | str, open_enum_validator(TypeV2DomainsUserProfilesRequest)
]
