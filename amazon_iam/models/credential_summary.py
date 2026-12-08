from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CredentialSummary(SdkBaseModel):
    seen_at: Optional[str] = Field(default=UNSET, alias="seenAt")
    """The ISO-8601 time stamp of when the certificate was last used in a temporary credential request."""

    serial_number: Optional[str] = Field(default=UNSET, alias="serialNumber")
    """The serial number of the certificate."""

    issuer: Optional[str] = UNSET
    """The fully qualified domain name of the issuing certificate for the presented end-entity certificate."""

    enabled: Optional[bool] = UNSET
    """Indicates whether the credential is enabled."""

    x509_certificate_data: Optional[str] = Field(default=UNSET, alias="x509CertificateData")
    """The PEM-encoded data of the certificate."""

    failed: Optional[bool] = UNSET
    """Indicates whether the temporary credential request was successful."""


class CredentialSummaryDict(TypedDict):
    seen_at: NotRequired[str]
    serial_number: NotRequired[str]
    issuer: NotRequired[str]
    enabled: NotRequired[bool]
    x509_certificate_data: NotRequired[str]
    failed: NotRequired[bool]
