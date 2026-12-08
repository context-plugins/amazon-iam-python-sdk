from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .profile_detail import ProfileDetail, ProfileDetailDict


class ProfileDetailResponse(SdkBaseModel):
    profile: Optional[ProfileDetail] = UNSET


class ProfileDetailResponseDict(TypedDict):
    profile: NotRequired[ProfileDetailDict]
