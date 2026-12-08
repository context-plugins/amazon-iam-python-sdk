from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetServerCertificateRequest(SdkBaseModel):
    action: Literal["GetServerCertificate"] = Field(default="GetServerCertificate", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    server_certificate_name: str = Field(alias="ServerCertificateName")
    """The name of the server certificate you want to retrieve information about. This parameter allows (through its
    regex pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You
    can also include any of the following characters: _+=,.@-"""


class ActionGetServerCertificateRequestDict(TypedDict):
    action: Literal["GetServerCertificate"]
    version: Literal["2010-05-08"]
    server_certificate_name: str
