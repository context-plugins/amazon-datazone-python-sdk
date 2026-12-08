from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResolutionStrategy(str, Enum):
    """The mechanism used to resolve the account selection from the account pool."""

    MANUAL = "MANUAL"

    __str__ = str.__str__


ResolutionStrategyOrStr: TypeAlias = Annotated[ResolutionStrategy | str, open_enum_validator(ResolutionStrategy)]
