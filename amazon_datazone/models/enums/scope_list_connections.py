from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ScopeListConnections(str, Enum):
    DOMAIN = "DOMAIN"
    PROJECT = "PROJECT"

    __str__ = str.__str__


ScopeListConnectionsOrStr: TypeAlias = Annotated[ScopeListConnections | str, open_enum_validator(ScopeListConnections)]
