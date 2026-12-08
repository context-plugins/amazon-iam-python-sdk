from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.status_variant_jnmtou import StatusVariantJnmtouOrStr


class ActionUpdateSshPublicKeyRequest(SdkBaseModel):
    action: Literal["UpdateSSHPublicKey"] = Field(default="UpdateSSHPublicKey", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: str = Field(alias="UserName")
    """The name of the IAM user associated with the SSH public key. This parameter allows (through its regex pattern) a
    string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include
    any of the following characters: _+=,.@-"""

    ssh_public_key_id: str = Field(alias="SSHPublicKeyId")
    """The unique identifier for the SSH public key. This parameter allows (through its regex pattern) a string of
    characters that can consist of any upper or lowercased letter or digit."""

    status: StatusVariantJnmtouOrStr = Field(alias="Status")
    """The status to assign to the SSH public key. Active means that the key can be used for authentication with an
    CodeCommit repository. Inactive means that the key cannot be used."""


class ActionUpdateSshPublicKeyRequestDict(TypedDict):
    action: Literal["UpdateSSHPublicKey"]
    version: Literal["2010-05-08"]
    user_name: str
    ssh_public_key_id: str
    status: StatusVariantJnmtouOrStr
