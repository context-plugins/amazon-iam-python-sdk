from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .profile_detail import ProfileDetail, ProfileDetailDict


class PutAttributeMappingResponse(SdkBaseModel):
    profile: ProfileDetail


class PutAttributeMappingResponseDict(TypedDict):
    profile: ProfileDetailDict
