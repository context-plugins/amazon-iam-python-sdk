from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCreateServiceSpecificCredentialRequest(SdkBaseModel):
    action: Literal["CreateServiceSpecificCredential"] = Field(
        default="CreateServiceSpecificCredential", alias="Action"
    )
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: str = Field(alias="UserName")
    """The name of the IAM user that is to be associated with the credentials. The new service-specific credentials have
    the same permissions as the associated user except that they can be used only to access the specified service. This
    parameter allows (through its regex pattern) a string of characters consisting of upper and lowercase alphanumeric
    characters with no spaces. You can also include any of the following characters: _+=,.@-"""

    service_name: str = Field(alias="ServiceName")
    """The name of the Amazon Web Services service that is to be associated with the credentials. The service you
    specify here is the only service that can be accessed using these credentials."""

    credential_age_days: Optional[int] = Field(default=UNSET, alias="CredentialAgeDays")
    """The number of days until the service specific credential expires. This field is only valid for services that
    support long-term API keys and must be a positive integer. When not specified, the credential will not expire. To
    see which services support long-term API keys, refer to API keys for Amazon Web Services services in the IAM User
    Guide."""


class ActionCreateServiceSpecificCredentialRequestDict(TypedDict):
    action: Literal["CreateServiceSpecificCredential"]
    version: Literal["2010-05-08"]
    user_name: str
    service_name: str
    credential_age_days: NotRequired[int]
