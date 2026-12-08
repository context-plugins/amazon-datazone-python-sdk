from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_amazon_data_zone_notebooks_api import StatusAmazonDataZoneNotebooksApiOrStr
from .enums.type_amazon_data_zone_notebooks_api import TypeAmazonDataZoneNotebooksApiOrStr
from .environment_config import EnvironmentConfig, EnvironmentConfigDict
from .git_metadata import GitMetadata, GitMetadataDict
from .notebook_error import NotebookError, NotebookErrorDict


class UpdateNotebookOutput(SdkBaseModel):
    id: str
    """The identifier of the notebook."""

    name: str
    """The name of the notebook."""

    owning_project_id: str = Field(alias="owningProjectId")
    """The identifier of the project that owns the notebook."""

    domain_id: str = Field(alias="domainId")
    """The identifier of the Amazon SageMaker Unified Studio domain."""

    cell_order: list[dict[str, Any]] = Field(alias="cellOrder")
    """The ordered list of cells in the notebook."""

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

    locked_by: Optional[str] = Field(default=UNSET, alias="lockedBy")
    """The identifier of the user who locked the notebook."""

    locked_at: Optional[str] = Field(default=UNSET, alias="lockedAt")
    """The timestamp of when the notebook was locked."""

    lock_expires_at: Optional[str] = Field(default=UNSET, alias="lockExpiresAt")
    """The timestamp of when the notebook lock expires."""

    compute_id: Optional[str] = Field(default=UNSET, alias="computeId")
    """The identifier of the compute associated with the notebook."""

    metadata: Optional[dict[str, str]] = UNSET
    """The metadata of the notebook."""

    parameters: Optional[dict[str, str]] = UNSET
    """The sensitive parameters of the notebook."""

    environment_configuration: Optional[EnvironmentConfig] = Field(default=UNSET, alias="environmentConfiguration")
    error: Optional[NotebookError] = UNSET
    git_metadata: Optional[GitMetadata] = Field(default=UNSET, alias="gitMetadata")


class UpdateNotebookOutputDict(TypedDict):
    id: str
    name: str
    owning_project_id: str
    domain_id: str
    cell_order: list[dict[str, Any]]
    status: StatusAmazonDataZoneNotebooksApiOrStr
    type_: NotRequired[TypeAmazonDataZoneNotebooksApiOrStr]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    locked_by: NotRequired[str]
    locked_at: NotRequired[str]
    lock_expires_at: NotRequired[str]
    compute_id: NotRequired[str]
    metadata: NotRequired[dict[str, str]]
    parameters: NotRequired[dict[str, str]]
    environment_configuration: NotRequired[EnvironmentConfigDict]
    error: NotRequired[NotebookErrorDict]
    git_metadata: NotRequired[GitMetadataDict]
