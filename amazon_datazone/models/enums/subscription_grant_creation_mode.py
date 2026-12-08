from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SubscriptionGrantCreationMode(str, Enum):
    """Determines the subscription grant creation mode for this target, defining if grants are auto-created upon
    subscription approval or managed manually."""

    AUTOMATIC = "AUTOMATIC"
    MANUAL = "MANUAL"

    __str__ = str.__str__


SubscriptionGrantCreationModeOrStr: TypeAlias = Annotated[
    SubscriptionGrantCreationMode | str, open_enum_validator(SubscriptionGrantCreationMode)
]
