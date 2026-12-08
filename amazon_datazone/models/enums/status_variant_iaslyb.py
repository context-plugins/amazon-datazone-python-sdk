from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantIaslyb(str, Enum):
    """The status of the project profile."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusVariantIaslybOrStr: TypeAlias = Annotated[StatusVariantIaslyb | str, open_enum_validator(StatusVariantIaslyb)]
