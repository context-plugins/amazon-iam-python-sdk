from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .subject_detail import SubjectDetail, SubjectDetailDict


class SubjectDetailResponse(SdkBaseModel):
    subject: Optional[SubjectDetail] = UNSET


class SubjectDetailResponseDict(TypedDict):
    subject: NotRequired[SubjectDetailDict]
