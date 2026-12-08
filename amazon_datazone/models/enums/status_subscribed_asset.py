from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusSubscribedAsset(str, Enum):
    """The status of the asset for which the subscription grant is created."""

    GRANT_PENDING = "GRANT_PENDING"
    REVOKE_PENDING = "REVOKE_PENDING"
    GRANT_IN_PROGRESS = "GRANT_IN_PROGRESS"
    REVOKE_IN_PROGRESS = "REVOKE_IN_PROGRESS"
    GRANTED = "GRANTED"
    REVOKED = "REVOKED"
    GRANT_FAILED = "GRANT_FAILED"
    REVOKE_FAILED = "REVOKE_FAILED"

    __str__ = str.__str__


StatusSubscribedAssetOrStr: TypeAlias = Annotated[
    StatusSubscribedAsset | str, open_enum_validator(StatusSubscribedAsset)
]
