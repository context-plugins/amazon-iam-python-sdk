from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .instance_profile import InstanceProfile, InstanceProfileDict


class GetInstanceProfileResponse(SdkBaseModel):
    instance_profile: InstanceProfile = Field(alias="InstanceProfile")


class GetInstanceProfileResponseDict(TypedDict):
    instance_profile: InstanceProfileDict
