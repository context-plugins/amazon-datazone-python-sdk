from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantNvgvgb(str, Enum):
    """The status to be updated as part of the UpdateGlossary action."""

    DISABLED = "DISABLED"
    ENABLED = "ENABLED"

    __str__ = str.__str__


StatusVariantNvgvgbOrStr: TypeAlias = Annotated[StatusVariantNvgvgb | str, open_enum_validator(StatusVariantNvgvgb)]
