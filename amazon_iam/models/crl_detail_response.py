from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .crl_detail import CrlDetail, CrlDetailDict


class CrlDetailResponse(SdkBaseModel):
    crl: CrlDetail


class CrlDetailResponseDict(TypedDict):
    crl: CrlDetailDict
