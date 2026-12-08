from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ListingRevision(SdkBaseModel):
    id: str
    """An identifier of a revision of an asset published in a Amazon DataZone catalog."""

    revision: str
    """The details of a revision of an asset published in a Amazon DataZone catalog."""


class ListingRevisionDict(TypedDict):
    id: str
    revision: str
