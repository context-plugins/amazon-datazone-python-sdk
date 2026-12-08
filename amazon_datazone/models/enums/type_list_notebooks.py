from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeListNotebooks(str, Enum):
    DATA = "DATA"
    SQL = "SQL"

    __str__ = str.__str__


TypeListNotebooksOrStr: TypeAlias = Annotated[TypeListNotebooks | str, open_enum_validator(TypeListNotebooks)]
