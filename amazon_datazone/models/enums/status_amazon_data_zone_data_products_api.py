from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonDataZoneDataProductsApi(str, Enum):
    """The status of the data product."""

    CREATED = "CREATED"
    CREATING = "CREATING"
    CREATE_FAILED = "CREATE_FAILED"

    __str__ = str.__str__


StatusAmazonDataZoneDataProductsApiOrStr: TypeAlias = Annotated[
    StatusAmazonDataZoneDataProductsApi | str, open_enum_validator(StatusAmazonDataZoneDataProductsApi)
]
