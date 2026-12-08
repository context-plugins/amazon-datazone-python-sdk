from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DataProductItem(SdkBaseModel):
    item_type: Literal["ASSET"] = Field(default="ASSET", alias="itemType")
    """The type of the data product."""

    identifier: str
    """The ID of the data product."""

    revision: Optional[str] = UNSET
    """The revision of the data product."""

    glossary_terms: Optional[list[str]] = Field(default=UNSET, alias="glossaryTerms")
    """The glossary terms of the data product."""


class DataProductItemDict(TypedDict):
    item_type: Literal["ASSET"]
    identifier: str
    revision: NotRequired[str]
    glossary_terms: NotRequired[list[str]]
