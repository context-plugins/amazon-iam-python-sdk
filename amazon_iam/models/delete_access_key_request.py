from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteAccessKeyRequest(SdkBaseModel):
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the user whose access key pair you want to delete. This parameter allows (through its regex pattern)
    a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also
    include any of the following characters: _+=,.@-"""

    access_key_id: str = Field(alias="AccessKeyId")
    """The access key ID for the access key ID and secret access key you want to delete. This parameter allows (through
    its regex pattern) a string of characters that can consist of any upper or lowercased letter or digit."""


class DeleteAccessKeyRequestDict(TypedDict):
    user_name: NotRequired[str]
    access_key_id: str
