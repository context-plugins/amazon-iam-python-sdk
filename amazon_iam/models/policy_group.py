from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PolicyGroup(SdkBaseModel):
    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name (friendly name, not ARN) identifying the group."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The stable and unique string identifying the group. For more information about IDs, see IAM identifiers in the
    IAM User Guide."""


class PolicyGroupDict(TypedDict):
    group_name: NotRequired[str]
    group_id: NotRequired[str]
