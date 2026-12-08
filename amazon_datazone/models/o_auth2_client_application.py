from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class OAuth2ClientApplication(SdkBaseModel):
    user_managed_client_application_client_id: Optional[str] = Field(
        default=UNSET, alias="userManagedClientApplicationClientId"
    )
    """The user managed client application client ID in the OAuth2Client application."""

    a_ws_managed_client_application_reference: Optional[str] = Field(
        default=UNSET, alias="aWSManagedClientApplicationReference"
    )
    """The Amazon Web Services managed client application reference in the OAuth2Client application."""


class OAuth2ClientApplicationDict(TypedDict):
    user_managed_client_application_client_id: NotRequired[str]
    a_ws_managed_client_application_reference: NotRequired[str]
