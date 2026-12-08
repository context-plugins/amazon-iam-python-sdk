from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCreateAccessKeyRequest(SdkBaseModel):
    action: Literal["CreateAccessKey"] = Field(default="CreateAccessKey", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the IAM user that the new key will belong to. This parameter allows (through its regex pattern) a
    string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include
    any of the following characters: _+=,.@-"""


class ActionCreateAccessKeyRequestDict(TypedDict):
    action: Literal["CreateAccessKey"]
    version: Literal["2010-05-08"]
    user_name: NotRequired[str]
