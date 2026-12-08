from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class AccessKeyLastUsed(SdkBaseModel):
    last_used_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastUsedDate")
    """The date and time, in ISO 8601 date-time format, when the access key was most recently used. This field is null
    in the following situations: The user does not have an access key. An access key exists but has not been used since
    IAM began tracking this information. There is no sign-in data associated with the user."""

    service_name: str = Field(alias="ServiceName")
    """The name of the Amazon Web Services service with which this access key was most recently used. The value of this
    field is "N/A" in the following situations: The user does not have an access key. An access key exists but has not
    been used since IAM started tracking this information. There is no sign-in data associated with the user."""

    region: str = Field(alias="Region")
    """The Amazon Web Services Region where this access key was most recently used. The value for this field is "N/A" in
    the following situations: The user does not have an access key. An access key exists but has not been used since IAM
    began tracking this information. There is no sign-in data associated with the user. For more information about
    Amazon Web Services Regions, see Regions and endpoints in the Amazon Web Services General Reference."""


class AccessKeyLastUsedDict(TypedDict):
    last_used_date: NotRequired[RFC3339DateTime]
    service_name: str
    region: str
