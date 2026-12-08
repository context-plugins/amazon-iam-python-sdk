from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .access_key import AccessKey, AccessKeyDict


class CreateAccessKeyResponse(SdkBaseModel):
    access_key: AccessKey = Field(alias="AccessKey")


class CreateAccessKeyResponseDict(TypedDict):
    access_key: AccessKeyDict
