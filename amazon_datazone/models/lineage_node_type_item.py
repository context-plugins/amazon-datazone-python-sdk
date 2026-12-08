from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .form_entry_output import FormEntryOutput, FormEntryOutputDict


class LineageNodeTypeItem(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the domain where the data lineage node type lives."""

    name: Optional[str] = UNSET
    """The name of the data lineage node type."""

    description: Optional[str] = UNSET
    """The description of the data lineage node type."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp at which the data lineage node type was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user who created the data lineage node type."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp at which the data lineage node type was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user who updated the data lineage node type."""

    revision: str
    """The revision of the data lineage node type."""

    forms_output: dict[str, FormEntryOutput] = Field(alias="formsOutput")
    """The forms output of the data lineage node type."""


class LineageNodeTypeItemDict(TypedDict):
    domain_id: str
    name: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    revision: str
    forms_output: dict[str, FormEntryOutputDict]
