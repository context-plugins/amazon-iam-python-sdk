from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class GetMfaDeviceResponse(SdkBaseModel):
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The friendly name identifying the user."""

    serial_number: str = Field(alias="SerialNumber")
    """Serial number that uniquely identifies the MFA device. For this API, we only accept FIDO security key ARNs."""

    enable_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EnableDate")
    """The date that a specified user's MFA device was first enabled."""

    certifications: Optional[dict[str, str]] = Field(default=UNSET, alias="Certifications")
    """The certifications of a specified user's MFA device. We currently provide FIPS-140-2, FIPS-140-3, and FIDO
    certification levels obtained from FIDO Alliance Metadata Service (MDS)."""


class GetMfaDeviceResponseDict(TypedDict):
    user_name: NotRequired[str]
    serial_number: str
    enable_date: NotRequired[RFC3339DateTime]
    certifications: NotRequired[dict[str, str]]
