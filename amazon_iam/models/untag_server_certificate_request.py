from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class UntagServerCertificateRequest(SdkBaseModel):
    server_certificate_name: str = Field(alias="ServerCertificateName")
    """The name of the IAM server certificate from which you want to remove tags. This parameter allows (through its
    regex pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You
    can also include any of the following characters: _+=,.@-"""

    tag_keys: list[str] = Field(alias="TagKeys")
    """A list of key names as a simple array of strings. The tags with matching keys are removed from the specified IAM
    server certificate."""


class UntagServerCertificateRequestDict(TypedDict):
    server_certificate_name: str
    tag_keys: list[str]
