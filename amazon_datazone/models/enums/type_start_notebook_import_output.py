from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeStartNotebookImportOutput(str, Enum):
    """The type of the imported notebook."""

    DATA = "DATA"
    SQL = "SQL"

    __str__ = str.__str__


TypeStartNotebookImportOutputOrStr: TypeAlias = Annotated[
    TypeStartNotebookImportOutput | str, open_enum_validator(TypeStartNotebookImportOutput)
]
