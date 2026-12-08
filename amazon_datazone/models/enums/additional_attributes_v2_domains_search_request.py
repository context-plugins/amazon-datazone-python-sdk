from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalAttributesV2DomainsSearchRequest(str, Enum):
    FORMS = "FORMS"
    TIME_SERIES_DATA_POINT_FORMS = "TIME_SERIES_DATA_POINT_FORMS"
    TEXT_MATCH_RATIONALE = "TEXT_MATCH_RATIONALE"

    __str__ = str.__str__


AdditionalAttributesV2DomainsSearchRequestOrStr: TypeAlias = Annotated[
    AdditionalAttributesV2DomainsSearchRequest | str, open_enum_validator(AdditionalAttributesV2DomainsSearchRequest)
]
