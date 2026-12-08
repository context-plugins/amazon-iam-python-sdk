from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel
from .enums.status_ssh_public_key import StatusSshPublicKeyOrStr


class SshPublicKeyMetadata(SdkBaseModel):
    user_name: str = Field(alias="UserName")
    """The name of the IAM user associated with the SSH public key."""

    ssh_public_key_id: str = Field(alias="SSHPublicKeyId")
    """The unique identifier for the SSH public key."""

    status: StatusSshPublicKeyOrStr = Field(alias="Status")
    """The status of the SSH public key. Active means that the key can be used for authentication with an CodeCommit
    repository. Inactive means that the key cannot be used."""

    upload_date: RFC3339DateTime = Field(alias="UploadDate")
    """The date and time, in ISO 8601 date-time format, when the SSH public key was uploaded."""


class SshPublicKeyMetadataDict(TypedDict):
    user_name: str
    ssh_public_key_id: str
    status: StatusSshPublicKeyOrStr
    upload_date: RFC3339DateTime
