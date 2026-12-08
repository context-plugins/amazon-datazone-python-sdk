from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusV2DomainsFormTypesRequest(str, Enum):
    """The status of this Amazon DataZone metadata form type."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusV2DomainsFormTypesRequestOrStr: TypeAlias = Annotated[
    StatusV2DomainsFormTypesRequest | str, open_enum_validator(StatusV2DomainsFormTypesRequest)
]
