from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.status_ssh_public_key import StatusSshPublicKeyOrStr


class SshPublicKey(SdkBaseModel):
    user_name: str = Field(alias="UserName")
    """The name of the IAM user associated with the SSH public key."""

    ssh_public_key_id: str = Field(alias="SSHPublicKeyId")
    """The unique identifier for the SSH public key."""

    fingerprint: str = Field(alias="Fingerprint")
    """The MD5 message digest of the SSH public key."""

    ssh_public_key_body: str = Field(alias="SSHPublicKeyBody")
    """The SSH public key."""

    status: StatusSshPublicKeyOrStr = Field(alias="Status")
    """The status of the SSH public key. Active means that the key can be used for authentication with an CodeCommit
    repository. Inactive means that the key cannot be used."""

    upload_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="UploadDate")
    """The date and time, in ISO 8601 date-time format, when the SSH public key was uploaded."""


class SshPublicKeyDict(TypedDict):
    user_name: str
    ssh_public_key_id: str
    fingerprint: str
    ssh_public_key_body: str
    status: StatusSshPublicKeyOrStr
    upload_date: NotRequired[RFC3339DateTime]
