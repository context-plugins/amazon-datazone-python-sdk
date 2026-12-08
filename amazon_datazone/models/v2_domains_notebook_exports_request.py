from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.file_format_v2_domains_notebook_exports_request import FileFormatV2DomainsNotebookExportsRequestOrStr


class V2DomainsNotebookExportsRequest(SdkBaseModel):
    notebook_identifier: str = Field(alias="notebookIdentifier")
    """The identifier of the notebook to export."""

    owning_project_identifier: str = Field(alias="owningProjectIdentifier")
    """The identifier of the project that owns the notebook."""

    file_format: FileFormatV2DomainsNotebookExportsRequestOrStr = Field(alias="fileFormat")
    """The file format for the notebook export. Valid values are PDF and IPYNB."""

    client_token: Optional[str] = Field(default=UNSET, alias="clientToken")
    """A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated
    if not provided."""


class V2DomainsNotebookExportsRequestDict(TypedDict):
    notebook_identifier: str
    owning_project_identifier: str
    file_format: FileFormatV2DomainsNotebookExportsRequestOrStr
    client_token: NotRequired[str]
