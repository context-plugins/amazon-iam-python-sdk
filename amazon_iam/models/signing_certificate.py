from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_signing_certificate import StatusSigningCertificateOrStr


class SigningCertificate(SdkBaseModel):
    user_name: str = Field(alias="UserName")
    """The name of the user the signing certificate is associated with."""

    certificate_id: str = Field(alias="CertificateId")
    """The ID for the signing certificate."""

    certificate_body: str = Field(alias="CertificateBody")
    """The contents of the signing certificate."""

    status: StatusSigningCertificateOrStr = Field(alias="Status")
    """The status of the signing certificate. Active means that the key is valid for API calls, while Inactive means it
    is not."""

    upload_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UploadDate")
    """The date when the signing certificate was uploaded."""


class SigningCertificateDict(TypedDict):
    user_name: str
    certificate_id: str
    certificate_body: str
    status: StatusSigningCertificateOrStr
    upload_date: NotRequired[RFC3339DateTime]
