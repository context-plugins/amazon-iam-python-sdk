from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .profile_detail import ProfileDetail, ProfileDetailDict


class DeleteAttributeMappingResponse(SdkBaseModel):
    profile: ProfileDetail


class DeleteAttributeMappingResponseDict(TypedDict):
    profile: ProfileDetailDict
