from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeV2DomainsNotebookImportsRequest(str, Enum):
    """The type of the notebook to import. If not specified, defaults to DATA."""

    DATA = "DATA"
    SQL = "SQL"

    __str__ = str.__str__


TypeV2DomainsNotebookImportsRequestOrStr: TypeAlias = Annotated[
    TypeV2DomainsNotebookImportsRequest | str, open_enum_validator(TypeV2DomainsNotebookImportsRequest)
]
