from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class SubscribedListingInput(SdkBaseModel):
    identifier: str
    """The identifier of the published asset for which the subscription grant is to be created."""


class SubscribedListingInputDict(TypedDict):
    identifier: str
