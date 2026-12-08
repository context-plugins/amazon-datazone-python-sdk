from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ActionAmazonDataZoneOperationsApi(str, Enum):
    """The action of the rule."""

    CREATE_LISTING_CHANGE_SET = "CREATE_LISTING_CHANGE_SET"
    CREATE_SUBSCRIPTION_REQUEST = "CREATE_SUBSCRIPTION_REQUEST"

    __str__ = str.__str__


ActionAmazonDataZoneOperationsApiOrStr: TypeAlias = Annotated[
    ActionAmazonDataZoneOperationsApi | str, open_enum_validator(ActionAmazonDataZoneOperationsApi)
]
