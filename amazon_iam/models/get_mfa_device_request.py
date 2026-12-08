from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetMfaDeviceRequest(SdkBaseModel):
    serial_number: str = Field(alias="SerialNumber")
    """Serial number that uniquely identifies the MFA device. For this API, we only accept FIDO security key ARNs."""

    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The friendly name identifying the user."""


class GetMfaDeviceRequestDict(TypedDict):
    serial_number: str
    user_name: NotRequired[str]
