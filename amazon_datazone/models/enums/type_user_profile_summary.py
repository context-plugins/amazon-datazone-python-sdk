from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeUserProfileSummary(str, Enum):
    """The type of the user profile."""

    IAM = "IAM"
    SSO = "SSO"

    __str__ = str.__str__


TypeUserProfileSummaryOrStr: TypeAlias = Annotated[
    TypeUserProfileSummary | str, open_enum_validator(TypeUserProfileSummary)
]
