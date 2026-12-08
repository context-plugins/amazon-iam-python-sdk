from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetInstanceProfileRequest(SdkBaseModel):
    action: Literal["GetInstanceProfile"] = Field(default="GetInstanceProfile", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    instance_profile_name: str = Field(alias="InstanceProfileName")
    """The name of the instance profile to get information about. This parameter allows (through its regex pattern) a
    string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include
    any of the following characters: _+=,.@-"""


class ActionGetInstanceProfileRequestDict(TypedDict):
    action: Literal["GetInstanceProfile"]
    version: Literal["2010-05-08"]
    instance_profile_name: str
