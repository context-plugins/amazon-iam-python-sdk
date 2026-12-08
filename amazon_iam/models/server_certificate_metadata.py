from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ServerCertificateMetadata(SdkBaseModel):
    path: str = Field(alias="Path")
    """The path to the server certificate. For more information about paths, see IAM identifiers in the IAM User
    Guide."""

    server_certificate_name: str = Field(alias="ServerCertificateName")
    """The name that identifies the server certificate."""

    server_certificate_id: str = Field(alias="ServerCertificateId")
    """The stable and unique string identifying the server certificate. For more information about IDs, see IAM
    identifiers in the IAM User Guide."""

    arn: str = Field(alias="Arn")
    """The Amazon Resource Name (ARN) specifying the server certificate. For more information about ARNs and how to use
    them in policies, see IAM identifiers in the IAM User Guide."""

    upload_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UploadDate")
    """The date when the server certificate was uploaded."""

    expiration: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Expiration")
    """The date on which the certificate is set to expire."""


class ServerCertificateMetadataDict(TypedDict):
    path: str
    server_certificate_name: str
    server_certificate_id: str
    arn: str
    upload_date: NotRequired[RFC3339DateTime]
    expiration: NotRequired[RFC3339DateTime]
