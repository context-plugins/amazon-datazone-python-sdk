from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneRevisionsApi(str, Enum):
    """The status of the data product revision."""

    CREATED = "CREATED"
    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"

    __str__ = str.__str__


StatusAmazonDataZoneRevisionsApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneRevisionsApi | str, open_enum_validator(StatusAmazonDataZoneRevisionsApi)
]
