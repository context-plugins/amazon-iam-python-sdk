from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .login_profile import LoginProfile, LoginProfileDict


class GetLoginProfileResponse(SdkBaseModel):
    login_profile: LoginProfile = Field(alias="LoginProfile")


class GetLoginProfileResponseDict(TypedDict):
    login_profile: LoginProfileDict
