from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .form_output import FormOutput, FormOutputDict


class LineageNodeItem(SdkBaseModel):
    domain_id: str = Field(alias="domainId")
    """The ID of the domain of the data lineage node."""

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
    """The name of the type of the data lineage node."""

    type_revision: Optional[str] = Field(default=UNSET, alias="typeRevision")
    """The type of the revision of the data lineage node."""

    source_identifier: Optional[str] = Field(default=UNSET, alias="sourceIdentifier")
    """The alternate ID of the data lineage node."""

    event_timestamp: Optional[str] = Field(default=UNSET, alias="eventTimestamp")
    """The event timestamp of the data lineage node."""

    forms_output: Optional[list[FormOutput]] = Field(default=UNSET, alias="formsOutput")
    """The forms included in the additional attributes of a data lineage node."""

    upstream_lineage_node_ids: Optional[list[str]] = Field(default=UNSET, alias="upstreamLineageNodeIds")
    """The IDs of the upstream data lineage nodes."""

    downstream_lineage_node_ids: Optional[list[str]] = Field(default=UNSET, alias="downstreamLineageNodeIds")
    """The IDs of the downstream data lineage nodes."""


class LineageNodeItemDict(TypedDict):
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
    upstream_lineage_node_ids: NotRequired[list[str]]
    downstream_lineage_node_ids: NotRequired[list[str]]
