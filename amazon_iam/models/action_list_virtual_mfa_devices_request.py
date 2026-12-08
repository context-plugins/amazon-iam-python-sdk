from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.assignment_status import AssignmentStatusOrStr


class ActionListVirtualMfaDevicesRequest(SdkBaseModel):
    action: Literal["ListVirtualMFADevices"] = Field(default="ListVirtualMFADevices", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    assignment_status: Optional[AssignmentStatusOrStr] = Field(default=UNSET, alias="AssignmentStatus")
    """The status (Unassigned or Assigned) of the devices to list. If you do not specify an AssignmentStatus, the
    operation defaults to Any, which lists both assigned and unassigned virtual MFA devices.,"""

    marker: Optional[str] = Field(default=UNSET, alias="Marker")
    """Use this parameter only when paginating results and only after you receive a response indicating that the results
    are truncated. Set it to the value of the Marker element in the response that you received to indicate where the
    next call should start."""

    max_items: Optional[int] = Field(default=UNSET, alias="MaxItems")
    """Use this only when paginating results to indicate the maximum number of items you want in the response. If
    additional items exist beyond the maximum you specify, the IsTruncated response element is true. If you do not
    include this parameter, the number of items defaults to 100. Note that IAM might return fewer results, even when
    there are more results available. In that case, the IsTruncated response element returns true, and Marker contains a
    value to include in the subsequent call that tells the service where to continue from."""


class ActionListVirtualMfaDevicesRequestDict(TypedDict):
    action: Literal["ListVirtualMFADevices"]
    version: Literal["2010-05-08"]
    assignment_status: NotRequired[AssignmentStatusOrStr]
    marker: NotRequired[str]
    max_items: NotRequired[int]
