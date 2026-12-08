from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ErrorType(str, Enum):
    """The type of the error message that is returned if the operation cannot be successfully completed."""

    ACCESS_DENIED_EXCEPTION = "ACCESS_DENIED_EXCEPTION"
    CONFLICT_EXCEPTION = "CONFLICT_EXCEPTION"
    INTERNAL_SERVER_EXCEPTION = "INTERNAL_SERVER_EXCEPTION"
    RESOURCE_NOT_FOUND_EXCEPTION = "RESOURCE_NOT_FOUND_EXCEPTION"
    SERVICE_QUOTA_EXCEEDED_EXCEPTION = "SERVICE_QUOTA_EXCEEDED_EXCEPTION"
    THROTTLING_EXCEPTION = "THROTTLING_EXCEPTION"
    VALIDATION_EXCEPTION = "VALIDATION_EXCEPTION"

    __str__ = str.__str__


ErrorTypeOrStr: TypeAlias = Annotated[ErrorType | str, open_enum_validator(ErrorType)]
