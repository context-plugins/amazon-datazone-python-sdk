from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FileFormatV2DomainsNotebookExportsRequest(str, Enum):
    """The file format for the notebook export. Valid values are PDF and IPYNB."""

    PDF = "PDF"
    IPYNB = "IPYNB"

    __str__ = str.__str__


FileFormatV2DomainsNotebookExportsRequestOrStr: TypeAlias = Annotated[
    FileFormatV2DomainsNotebookExportsRequest | str, open_enum_validator(FileFormatV2DomainsNotebookExportsRequest)
]
