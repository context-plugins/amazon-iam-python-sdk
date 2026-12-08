from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionUploadSshPublicKeyRequest(SdkBaseModel):
    action: Literal["UploadSSHPublicKey"] = Field(default="UploadSSHPublicKey", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: str = Field(alias="UserName")
    """The name of the IAM user to associate the SSH public key with. This parameter allows (through its regex pattern)
    a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also
    include any of the following characters: _+=,.@-"""

    ssh_public_key_body: str = Field(alias="SSHPublicKeyBody")
    r"""The SSH public key. The public key must be encoded in ssh-rsa format or PEM format. The minimum bit-length of
    the public key is 2048 bits. For example, you can generate a 2048-bit key, and the resulting PEM file is 1679 bytes
    long. The regex pattern used to validate this parameter is a string of characters consisting of the following: Any
    printable ASCII character ranging from the space character (\u0020) through the end of the ASCII character range The
    printable characters in the Basic Latin and Latin-1 Supplement character set (through \u00FF) The special characters
    tab (\u0009), line feed ("""


class ActionUploadSshPublicKeyRequestDict(TypedDict):
    action: Literal["UploadSSHPublicKey"]
    version: Literal["2010-05-08"]
    user_name: str
    ssh_public_key_body: str
