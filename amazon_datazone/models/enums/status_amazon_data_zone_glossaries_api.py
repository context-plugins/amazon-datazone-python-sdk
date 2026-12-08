from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneGlossariesApi(str, Enum):
    """The status of this business glossary."""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


StatusAmazonDataZoneGlossariesApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneGlossariesApi | str, open_enum_validator(StatusAmazonDataZoneGlossariesApi)
]
