from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .form_output import FormOutput, FormOutputDict
from .lineage_node_reference import LineageNodeReference, LineageNodeReferenceDict


class GetLineageNodeOutput(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the domain where you're getting the data lineage node."""

    name: Optional[str] = UNSET
    """The name of the data lineage node."""

    description: Optional[str] = UNSET
    """The description of the data lineage node."""

    created_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="createdAt")
    """The timestamp at which the data lineage node was created."""

    created_by: Optional[str] = Field(default=UNSET, alias="createdBy")
    """The user who created the data lineage node."""

    updated_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="updatedAt")
    """The timestamp at which the data lineage node was updated."""

    updated_by: Optional[str] = Field(default=UNSET, alias="updatedBy")
    """The user who updated the data lineage node."""

    id: str
    """The ID of the data lineage node."""

    type_name: str = Field(alias="typeName")
    """The name of the type of the specified data lineage node."""

    type_revision: Optional[str] = Field(default=UNSET, alias="typeRevision")
    """The revision type of the specified data lineage node."""

    source_identifier: Optional[str] = Field(default=UNSET, alias="sourceIdentifier")
    """The source identifier of the data lineage node."""

    event_timestamp: Optional[str] = Field(default=UNSET, alias="eventTimestamp")
    """The timestamp of the event described in the data lineage node."""

    forms_output: Optional[list[FormOutput]] = Field(default=UNSET, alias="formsOutput")
    """The metadata of the specified data lineage node."""

    upstream_nodes: Optional[list[LineageNodeReference]] = Field(default=UNSET, alias="upstreamNodes")
    """The upstream nodes of the specified data lineage node."""

    downstream_nodes: Optional[list[LineageNodeReference]] = Field(default=UNSET, alias="downstreamNodes")
    """The downsteam nodes of the specified data lineage node."""


class GetLineageNodeOutputDict(TypedDict):
    domain_id: str
    name: NotRequired[str]
    description: NotRequired[str]
    created_at: NotRequired[RFC3339DateTime]
    created_by: NotRequired[str]
    updated_at: NotRequired[RFC3339DateTime]
    updated_by: NotRequired[str]
    id: str
    type_name: str
    type_revision: NotRequired[str]
    source_identifier: NotRequired[str]
    event_timestamp: NotRequired[str]
    forms_output: NotRequired[list[FormOutputDict]]
    upstream_nodes: NotRequired[list[LineageNodeReferenceDict]]
    downstream_nodes: NotRequired[list[LineageNodeReferenceDict]]
