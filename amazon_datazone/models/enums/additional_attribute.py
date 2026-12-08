from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdditionalAttribute(str, Enum):
    FORMS = "FORMS"
    TIME_SERIES_DATA_POINT_FORMS = "TIME_SERIES_DATA_POINT_FORMS"
    TEXT_MATCH_RATIONALE = "TEXT_MATCH_RATIONALE"

    __str__ = str.__str__


AdditionalAttributeOrStr: TypeAlias = Annotated[AdditionalAttribute | str, open_enum_validator(AdditionalAttribute)]
