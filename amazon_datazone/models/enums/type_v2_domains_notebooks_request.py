from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeV2DomainsNotebooksRequest(str, Enum):
    """The updated type of the notebook."""

    DATA = "DATA"
    SQL = "SQL"

    __str__ = str.__str__


TypeV2DomainsNotebooksRequestOrStr: TypeAlias = Annotated[
    TypeV2DomainsNotebooksRequest | str, open_enum_validator(TypeV2DomainsNotebooksRequest)
]
