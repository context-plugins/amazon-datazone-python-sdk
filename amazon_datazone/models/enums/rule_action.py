from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class RuleAction(str, Enum):
    CREATE_LISTING_CHANGE_SET = "CREATE_LISTING_CHANGE_SET"
    CREATE_SUBSCRIPTION_REQUEST = "CREATE_SUBSCRIPTION_REQUEST"

    __str__ = str.__str__


RuleActionOrStr: TypeAlias = Annotated[RuleAction | str, open_enum_validator(RuleAction)]
