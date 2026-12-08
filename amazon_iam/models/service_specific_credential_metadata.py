from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_aws_identity_and_access_management_service_specific_credential_api import (
    StatusAwsIdentityAndAccessManagementServiceSpecificCredentialApiOrStr,
)


class ServiceSpecificCredentialMetadata(SdkBaseModel):
    user_name: str = Field(alias="UserName")
    """The name of the IAM user associated with the service-specific credential."""

    status: StatusAwsIdentityAndAccessManagementServiceSpecificCredentialApiOrStr = Field(alias="Status")
    """The status of the service-specific credential. Active means that the key is valid for API calls, while Inactive
    means it is not."""

    service_user_name: Optional[str] = Field(default=UNSET, alias="ServiceUserName")
    """The generated user name for the service-specific credential."""

    service_credential_alias: Optional[str] = Field(default=UNSET, alias="ServiceCredentialAlias")
    """For Bedrock API keys and CloudWatch Logs API keys, this is the public portion of the credential that includes the
    IAM user name and a suffix containing version and creation information."""

    create_date: RFC3339DateTime = Field(alias="CreateDate")
    """The date and time, in ISO 8601 date-time format, when the service-specific credential were created."""

    expiration_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ExpirationDate")
    """The date and time when the service specific credential expires. This field is only present for Bedrock API keys
    and CloudWatch Logs API keys that were created with an expiration period."""

    service_specific_credential_id: str = Field(alias="ServiceSpecificCredentialId")
    """The unique identifier for the service-specific credential."""

    service_name: str = Field(alias="ServiceName")
    """The name of the service associated with the service-specific credential."""


class ServiceSpecificCredentialMetadataDict(TypedDict):
    user_name: str
    status: StatusAwsIdentityAndAccessManagementServiceSpecificCredentialApiOrStr
    service_user_name: NotRequired[str]
    service_credential_alias: NotRequired[str]
    create_date: RFC3339DateTime
    expiration_date: NotRequired[RFC3339DateTime]
    service_specific_credential_id: str
    service_name: str
