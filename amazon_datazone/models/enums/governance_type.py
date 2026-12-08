from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class GovernanceType(str, Enum):
    """The governance type of the Spark EMR."""

    AWS_MANAGED = "AWS_MANAGED"
    USER_MANAGED = "USER_MANAGED"

    __str__ = str.__str__


GovernanceTypeOrStr: TypeAlias = Annotated[GovernanceType | str, open_enum_validator(GovernanceType)]
