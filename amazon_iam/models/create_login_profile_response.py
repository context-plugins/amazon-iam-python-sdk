from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .login_profile import LoginProfile, LoginProfileDict


class CreateLoginProfileResponse(SdkBaseModel):
    login_profile: LoginProfile = Field(alias="LoginProfile")


class CreateLoginProfileResponseDict(TypedDict):
    login_profile: LoginProfileDict
