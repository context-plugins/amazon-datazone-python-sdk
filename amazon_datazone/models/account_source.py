from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .account_info import AccountInfo, AccountInfoDict
from .custom_account_pool_handler import CustomAccountPoolHandler, CustomAccountPoolHandlerDict


class AccountSource(SdkBaseModel):
    """Exactly one member is set."""

    accounts: Optional[list[AccountInfo]] = UNSET
    """The static list of accounts within an account pool."""

    custom_account_pool_handler: Optional[CustomAccountPoolHandler] = Field(
        default=UNSET, alias="customAccountPoolHandler"
    )


class AccountSourceDict(TypedDict):
    accounts: NotRequired[list[AccountInfoDict]]
    custom_account_pool_handler: NotRequired[CustomAccountPoolHandlerDict]
