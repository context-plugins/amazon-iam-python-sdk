from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RoleLastUsed(SdkBaseModel):
    last_used_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUsedDate")
    """The date and time, in ISO 8601 date-time format that the role was last used. This field is null if the role has
    not been used within the IAM tracking period. For more information about the tracking period, see Regions where data
    is tracked in the IAM User Guide."""

    region: Optional[str] = Field(default=UNSET, alias="Region")
    """The name of the Amazon Web Services Region in which the role was last used."""


class RoleLastUsedDict(TypedDict):
    last_used_date: NotRequired[RFC3339DateTime]
    region: NotRequired[str]
