from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusVariantJnvlzk(str, Enum):
    """The status to be updated as part of the UpdateGlossaryTerm action."""

    ENABLED = "ENABLED"
    DISABLED = "DISABLED"

    __str__ = str.__str__


StatusVariantJnvlzkOrStr: TypeAlias = Annotated[StatusVariantJnvlzk | str, open_enum_validator(StatusVariantJnvlzk)]
