from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantKcqnwj(str, Enum):
    """The status of the group profile that is updated."""

    ASSIGNED = "ASSIGNED"
    NOT_ASSIGNED = "NOT_ASSIGNED"

    __str__ = str.__str__


StatusVariantKcqnwjOrStr: TypeAlias = Annotated[StatusVariantKcqnwj | str, open_enum_validator(StatusVariantKcqnwj)]
