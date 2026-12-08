from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .virtual_mfa_device import VirtualMfaDevice, VirtualMfaDeviceDict


class ListVirtualMfaDevicesResponse(SdkBaseModel):
    virtual_mfa_devices: list[VirtualMfaDevice] = Field(alias="VirtualMFADevices")
    """The list of virtual MFA devices in the current account that match the AssignmentStatus value that was passed in
    the request."""

    is_truncated: Optional[bool] = Field(default=UNSET, alias="IsTruncated")
    """A flag that indicates whether there are more items to return. If your results were truncated, you can make a
    subsequent pagination request using the Marker request parameter to retrieve more items. Note that IAM might return
    fewer than the MaxItems number of results even when there are more results available. We recommend that you check
    IsTruncated after every call to ensure that you receive all your results."""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """When IsTruncated is true, this element is present and contains the value to use for the Marker parameter in a
    subsequent pagination request."""


class ListVirtualMfaDevicesResponseDict(TypedDict):
    virtual_mfa_devices: list[VirtualMfaDeviceDict]
    is_truncated: NotRequired[bool]
    marker: NotRequired[str]
