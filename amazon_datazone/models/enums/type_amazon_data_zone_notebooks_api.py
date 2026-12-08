from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonDataZoneNotebooksApi(str, Enum):
    """The type of the notebook."""

    DATA = "DATA"
    SQL = "SQL"

    __str__ = str.__str__


TypeAmazonDataZoneNotebooksApiOrStr: TypeAlias = Annotated[
    TypeAmazonDataZoneNotebooksApi | str, open_enum_validator(TypeAmazonDataZoneNotebooksApi)
]
