from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class NetworkAccessType(str, Enum):
    """The network access type for the notebook run. Valid values are PUBLIC_INTERNET_ONLY and VPC_ONLY."""

    PUBLIC_INTERNET_ONLY = "PUBLIC_INTERNET_ONLY"
    VPC_ONLY = "VPC_ONLY"

    __str__ = str.__str__


NetworkAccessTypeOrStr: TypeAlias = Annotated[NetworkAccessType | str, open_enum_validator(NetworkAccessType)]
