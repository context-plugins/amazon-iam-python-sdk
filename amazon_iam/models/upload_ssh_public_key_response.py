from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ssh_public_key import SshPublicKey, SshPublicKeyDict


class UploadSshPublicKeyResponse(SdkBaseModel):
    ssh_public_key: Optional[SshPublicKey] = Field(default=UNSET, alias="SSHPublicKey")


class UploadSshPublicKeyResponseDict(TypedDict):
    ssh_public_key: NotRequired[SshPublicKeyDict]
