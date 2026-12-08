from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionEnableMfaDeviceRequest(SdkBaseModel):
    action: Literal["EnableMFADevice"] = Field(default="EnableMFADevice", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: str = Field(alias="UserName")
    """The name of the IAM user for whom you want to enable the MFA device. This parameter allows (through its regex
    pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can
    also include any of the following characters: _+=,.@-"""

    serial_number: str = Field(alias="SerialNumber")
    """The serial number that uniquely identifies the MFA device. For virtual MFA devices, the serial number is the
    device ARN. This parameter allows (through its regex pattern) a string of characters consisting of upper and
    lowercase alphanumeric characters with no spaces. You can also include any of the following characters: =,.@:/-"""

    authentication_code1: str = Field(alias="AuthenticationCode1")
    """An authentication code emitted by the device. The format for this parameter is a string of six digits. Submit
    your request immediately after generating the authentication codes. If you generate the codes and then wait too long
    to submit the request, the MFA device successfully associates with the user but the MFA device becomes out of sync.
    This happens because time-based one-time passwords (TOTP) expire after a short period of time. If this happens, you
    can resync the device."""

    authentication_code2: str = Field(alias="AuthenticationCode2")
    """A subsequent authentication code emitted by the device. The format for this parameter is a string of six digits.
    Submit your request immediately after generating the authentication codes. If you generate the codes and then wait
    too long to submit the request, the MFA device successfully associates with the user but the MFA device becomes out
    of sync. This happens because time-based one-time passwords (TOTP) expire after a short period of time. If this
    happens, you can resync the device."""


class ActionEnableMfaDeviceRequestDict(TypedDict):
    action: Literal["EnableMFADevice"]
    version: Literal["2010-05-08"]
    user_name: str
    serial_number: str
    authentication_code1: str
    authentication_code2: str
