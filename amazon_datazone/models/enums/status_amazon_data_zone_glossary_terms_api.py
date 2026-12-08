from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneGlossaryTermsApi(str, Enum):
    """The status of this business glossary term."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusAmazonDataZoneGlossaryTermsApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneGlossaryTermsApi | str, open_enum_validator(StatusAmazonDataZoneGlossaryTermsApi)
]
