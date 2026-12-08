from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonDataZoneDomainsApi(str, Enum):
    """The type of single sign-on in Amazon DataZone."""

    IAM_IDC = "IAM_IDC"
    DISABLED = "DISABLED"

    __str__ = str.__str__


TypeAmazonDataZoneDomainsApiOrStr: TypeAlias = Annotated[
    TypeAmazonDataZoneDomainsApi | str, open_enum_validator(TypeAmazonDataZoneDomainsApi)
]
