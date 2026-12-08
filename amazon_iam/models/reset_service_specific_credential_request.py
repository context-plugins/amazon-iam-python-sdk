from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ResetServiceSpecificCredentialRequest(SdkBaseModel):
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the IAM user associated with the service-specific credential. If this value is not specified, then
    the operation assumes the user whose credentials are used to call the operation. This parameter allows (through its
    regex pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You
    can also include any of the following characters: _+=,.@-"""

    service_specific_credential_id: str = Field(alias="ServiceSpecificCredentialId")
    """The unique identifier of the service-specific credential. This parameter allows (through its regex pattern) a
    string of characters that can consist of any upper or lowercased letter or digit."""


class ResetServiceSpecificCredentialRequestDict(TypedDict):
    user_name: NotRequired[str]
    service_specific_credential_id: str
