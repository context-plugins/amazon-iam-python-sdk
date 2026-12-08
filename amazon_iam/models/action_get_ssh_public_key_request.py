from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.encoding import EncodingOrStr


class ActionGetSshPublicKeyRequest(SdkBaseModel):
    action: Literal["GetSSHPublicKey"] = Field(default="GetSSHPublicKey", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: str = Field(alias="UserName")
    """The name of the IAM user associated with the SSH public key. This parameter allows (through its regex pattern) a
    string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include
    any of the following characters: _+=,.@-"""

    ssh_public_key_id: str = Field(alias="SSHPublicKeyId")
    """The unique identifier for the SSH public key. This parameter allows (through its regex pattern) a string of
    characters that can consist of any upper or lowercased letter or digit."""

    encoding: EncodingOrStr = Field(alias="Encoding")
    """Specifies the public key encoding format to use in the response. To retrieve the public key in ssh-rsa format,
    use SSH. To retrieve the public key in PEM format, use PEM."""


class ActionGetSshPublicKeyRequestDict(TypedDict):
    action: Literal["GetSSHPublicKey"]
    version: Literal["2010-05-08"]
    user_name: str
    ssh_public_key_id: str
    encoding: EncodingOrStr
