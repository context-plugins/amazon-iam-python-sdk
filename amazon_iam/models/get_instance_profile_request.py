from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetInstanceProfileRequest(SdkBaseModel):
    instance_profile_name: str = Field(alias="InstanceProfileName")
    """The name of the instance profile to get information about. This parameter allows (through its regex pattern) a
    string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include
    any of the following characters: _+=,.@-"""


class GetInstanceProfileRequestDict(TypedDict):
    instance_profile_name: str
