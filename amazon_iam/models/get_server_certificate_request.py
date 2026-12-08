from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class GetServerCertificateRequest(SdkBaseModel):
    server_certificate_name: str = Field(alias="ServerCertificateName")
    """The name of the server certificate you want to retrieve information about. This parameter allows (through its
    regex pattern) a string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You
    can also include any of the following characters: _+=,.@-"""


class GetServerCertificateRequestDict(TypedDict):
    server_certificate_name: str
