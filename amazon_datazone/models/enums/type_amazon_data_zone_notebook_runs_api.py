from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TypeAmazonDataZoneNotebookRunsApi(str, Enum):
    """The type of the trigger source. Valid values are MANUAL, SCHEDULED, and WORKFLOW."""

    MANUAL = "MANUAL"
    SCHEDULED = "SCHEDULED"
    WORKFLOW = "WORKFLOW"

    __str__ = str.__str__


TypeAmazonDataZoneNotebookRunsApiOrStr: TypeAlias = Annotated[
    TypeAmazonDataZoneNotebookRunsApi | str, open_enum_validator(TypeAmazonDataZoneNotebookRunsApi)
]
