from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_data_zone_notebooks_api import StatusAmazonDataZoneNotebooksApiOrStr
from .enums.type_amazon_data_zone_notebooks_api import TypeAmazonDataZoneNotebooksApiOrStr


class NotebookSummary(SdkBaseModel):
    id: str
    """The identifier of the notebook."""

    name: str
    """The name of the notebook."""

    owning_project_id: str = Field(alias="owningProjectId")
    """The identifier of the project that owns the notebook."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon SageMaker Unified Studio domain."""

    status: StatusAmazonDataZoneNotebooksApiOrStr
    """The status of the notebook."""

    type_: Optional[TypeAmazonDataZoneNotebooksApiOrStr] = Field(default=UNSET, alias="type")
    """The type of the notebook."""

    description: Optional[str] = UNSET
    """The description of the notebook."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp of when the notebook was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The identifier of the user who created the notebook."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp of when the notebook was last updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The identifier of the user who last updated the notebook."""


class NotebookSummaryDict(TypedDict):
    id: str
    name: str
    owning_project_id: str
    domain_id: str
    status: StatusAmazonDataZoneNotebooksApiOrStr
    type_: NotRequired[TypeAmazonDataZoneNotebooksApiOrStr]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
