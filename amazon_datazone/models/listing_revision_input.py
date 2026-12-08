from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListingRevisionInput(SdkBaseModel):
    identifier: str
    """An identifier of revision to be made to an asset published in a Amazon DataZone catalog."""

    revision: str
    """The details of a revision to be made to an asset published in a Amazon DataZone catalog."""


class ListingRevisionInputDict(TypedDict):
    identifier: str
    revision: str
