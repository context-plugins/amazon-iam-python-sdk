from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionTagServerCertificateRequest(SdkBaseModel):
    action: Literal["TagServerCertificate"] = Field(default="TagServerCertificate", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    server_certificate_name: str = Field(alias="ServerCertificateName")
    """The name of the IAM server certificate to which you want to add tags. This parameter allows (through its regex
    pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can
    also include any of the following characters: _+=,.@-"""

    tags: list[TagModel] = Field(alias="Tags")
    """The list of tags that you want to attach to the IAM server certificate. Each tag consists of a key name and an
    associated value."""


class ActionTagServerCertificateRequestDict(TypedDict):
    action: Literal["TagServerCertificate"]
    version: Literal["2010-05-08"]
    server_certificate_name: str
    tags: list[TagModelDict]
