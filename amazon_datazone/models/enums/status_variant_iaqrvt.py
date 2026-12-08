from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantIaqrvt(str, Enum):
    """The status of a project profile."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusVariantIaqrvtOrStr: TypeAlias = Annotated[StatusVariantIaqrvt | str, open_enum_validator(StatusVariantIaqrvt)]
