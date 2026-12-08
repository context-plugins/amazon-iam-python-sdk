from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_access_key_metadata import StatusAccessKeyMetadataOrStr


class AccessKeyMetadata(SdkBaseModel):
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the IAM user that the key is associated with."""

    access_key_id: Optional[str] = Field(default=UNSET, alias="AccessKeyId")
    """The ID for this access key."""

    status: Optional[StatusAccessKeyMetadataOrStr] = Field(default=UNSET, alias="Status")
    """The status of the access key. Active means that the key is valid for API calls; Inactive means it is not."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date when the access key was created."""


class AccessKeyMetadataDict(TypedDict):
    user_name: NotRequired[str]
    access_key_id: NotRequired[str]
    status: NotRequired[StatusAccessKeyMetadataOrStr]
    create_date: NotRequired[RFC3339DateTime]
