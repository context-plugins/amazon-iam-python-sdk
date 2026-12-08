from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .tag_model import TagModel, TagModelDict
from .user import User, UserDict


class VirtualMfaDevice(SdkBaseModel):
    serial_number: str = Field(alias="SerialNumber")
    """The serial number associated with VirtualMFADevice."""

    base32_string_seed: Optional[str] = Field(default=UNSET, alias="Base32StringSeed")
    """The base32 seed defined as specified in RFC3548. The Base32StringSeed is base32-encoded."""

    qr_code_png: Optional[str] = Field(default=UNSET, alias="QRCodePNG")
    """A QR code PNG image that encodes otpauth://totp/$virtualMFADeviceName@$AccountName?secret=$Base32String where
    $virtualMFADeviceName is one of the create call arguments. AccountName is the user name if set (otherwise, the
    account ID otherwise), and Base32String is the seed in base32 format. The Base32String value is base64-encoded."""

    user: Optional[User] = Field(default=UNSET, alias="User")
    enable_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EnableDate")
    """The date and time on which the virtual MFA device was enabled."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that are attached to the virtual MFA device. For more information about tagging, see Tagging IAM
    resources in the IAM User Guide."""


class VirtualMfaDeviceDict(TypedDict):
    serial_number: str
    base32_string_seed: NotRequired[str]
    qr_code_png: NotRequired[str]
    user: NotRequired[UserDict]
    enable_date: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
