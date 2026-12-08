from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status_variant_akjshq import StatusVariantAkjshqOrStr


class ActionUpdateAccessKeyRequest(SdkBaseModel):
    action: Literal["UpdateAccessKey"] = Field(default="UpdateAccessKey", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the user whose key you want to update. This parameter allows (through its regex pattern) a string of
    characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the
    following characters: _+=,.@-"""

    access_key_id: str = Field(alias="AccessKeyId")
    """The access key ID of the secret access key you want to update. This parameter allows (through its regex pattern)
    a string of characters that can consist of any upper or lowercased letter or digit."""

    status: StatusVariantAkjshqOrStr = Field(alias="Status")
    """The status you want to assign to the secret access key. Active means that the key can be used for programmatic
    calls to Amazon Web Services, while Inactive means that the key cannot be used."""


class ActionUpdateAccessKeyRequestDict(TypedDict):
    action: Literal["UpdateAccessKey"]
    version: Literal["2010-05-08"]
    user_name: NotRequired[str]
    access_key_id: str
    status: StatusVariantAkjshqOrStr
