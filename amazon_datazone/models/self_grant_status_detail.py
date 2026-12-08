from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_self_grant_status_detail import StatusSelfGrantStatusDetailOrStr


class SelfGrantStatusDetail(SdkBaseModel):
    database_name: str = Field(alias="databaseName")
    """The name of the database used for the data source."""

    schema_name: Optional[str] = Field(default=UNSET, alias="schemaName")
    """The name of the schema used in the data source."""

    status: StatusSelfGrantStatusDetailOrStr
    """The self granting status of the data source."""

    failure_cause: Optional[str] = Field(default=UNSET, alias="failureCause")
    """The reason for why the operation failed."""


class SelfGrantStatusDetailDict(TypedDict):
    database_name: str
    schema_name: NotRequired[str]
    status: StatusSelfGrantStatusDetailOrStr
    failure_cause: NotRequired[str]
