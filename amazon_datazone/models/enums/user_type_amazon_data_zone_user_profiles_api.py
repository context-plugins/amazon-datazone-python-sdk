from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class UserTypeAmazonDataZoneUserProfilesApi(str, Enum):
    """The user type of the user for which the user profile is created."""

    IAM_USER = "IAM_USER"
    IAM_ROLE = "IAM_ROLE"
    SSO_USER = "SSO_USER"
    IAM_ROLE_SESSION = "IAM_ROLE_SESSION"

    __str__ = str.__str__


UserTypeAmazonDataZoneUserProfilesApiOrStr: TypeAlias = Annotated[
    UserTypeAmazonDataZoneUserProfilesApi | str, open_enum_validator(UserTypeAmazonDataZoneUserProfilesApi)
]
