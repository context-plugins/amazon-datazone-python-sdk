from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class DataProductRevision(SdkBaseModel):
    domain_id: Optional[str] = Field(default=UNSET, alias="domainId")
    """The ID of the domain where the data product revision lives."""

    id: Optional[str] = UNSET
    """The ID of the data product revision."""

    revision: Optional[str] = UNSET
    """The data product revision."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp at which the data product revision was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user who created the data product revision."""


class DataProductRevisionDict(TypedDict):
    domain_id: NotRequired[str]
    id: NotRequired[str]
    revision: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
