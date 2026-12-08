from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetMfaDeviceRequest(SdkBaseModel):
    action: Literal["GetMFADevice"] = Field(default="GetMFADevice", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    serial_number: str = Field(alias="SerialNumber")
    """Serial number that uniquely identifies the MFA device. For this API, we only accept FIDO security key ARNs."""

    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The friendly name identifying the user."""


class ActionGetMfaDeviceRequestDict(TypedDict):
    action: Literal["GetMFADevice"]
    version: Literal["2010-05-08"]
    serial_number: str
    user_name: NotRequired[str]
