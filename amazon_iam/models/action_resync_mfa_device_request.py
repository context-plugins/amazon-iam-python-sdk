from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionResyncMfaDeviceRequest(SdkBaseModel):
    action: Literal["ResyncMFADevice"] = Field(default="ResyncMFADevice", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: str = Field(alias="UserName")
    """The name of the user whose MFA device you want to resynchronize. This parameter allows (through its regex
    pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can
    also include any of the following characters: _+=,.@-"""

    serial_number: str = Field(alias="SerialNumber")
    """Serial number that uniquely identifies the MFA device. This parameter allows (through its regex pattern) a string
    of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of
    the following characters: _+=,.@-"""

    authentication_code1: str = Field(alias="AuthenticationCode1")
    """An authentication code emitted by the device. The format for this parameter is a sequence of six digits."""

    authentication_code2: str = Field(alias="AuthenticationCode2")
    """A subsequent authentication code emitted by the device. The format for this parameter is a sequence of six
    digits."""


class ActionResyncMfaDeviceRequestDict(TypedDict):
    action: Literal["ResyncMFADevice"]
    version: Literal["2010-05-08"]
    user_name: str
    serial_number: str
    authentication_code1: str
    authentication_code2: str
