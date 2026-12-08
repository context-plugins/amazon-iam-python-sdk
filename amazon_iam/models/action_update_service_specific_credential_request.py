from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_fsloml import StatusVariantFslomlOrStr


class ActionUpdateServiceSpecificCredentialRequest(SdkBaseModel):
    action: Literal["UpdateServiceSpecificCredential"] = Field(
        default="UpdateServiceSpecificCredential", alias="Action"
    )
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the IAM user associated with the service-specific credential. If you do not specify this value, then
    the operation assumes the user whose credentials are used to call the operation. This parameter allows (through its
    regex pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You
    can also include any of the following characters: _+=,.@-"""

    service_specific_credential_id: str = Field(alias="ServiceSpecificCredentialId")
    """The unique identifier of the service-specific credential. This parameter allows (through its regex pattern) a
    string of characters that can consist of any upper or lowercased letter or digit."""

    status: StatusVariantFslomlOrStr = Field(alias="Status")
    """The status to be assigned to the service-specific credential."""


class ActionUpdateServiceSpecificCredentialRequestDict(TypedDict):
    action: Literal["UpdateServiceSpecificCredential"]
    version: Literal["2010-05-08"]
    user_name: NotRequired[str]
    service_specific_credential_id: str
    status: StatusVariantFslomlOrStr
