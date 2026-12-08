from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status import StatusOrStr


class AccessKey(SdkBaseModel):
    user_name: str = Field(alias="UserName")
    """The name of the IAM user that the access key is associated with."""

    access_key_id: str = Field(alias="AccessKeyId")
    """The ID for this access key."""

    status: StatusOrStr = Field(alias="Status")
    """The status of the access key. Active means that the key is valid for API calls, while Inactive means it is
    not."""

    secret_access_key: str = Field(alias="SecretAccessKey")
    """The secret key used to sign requests."""

    create_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreateDate")
    """The date when the access key was created."""


class AccessKeyDict(TypedDict):
    user_name: str
    access_key_id: str
    status: StatusOrStr
    secret_access_key: str
    create_date: NotRequired[RFC3339DateTime]
