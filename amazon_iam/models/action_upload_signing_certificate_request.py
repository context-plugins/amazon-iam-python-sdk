from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionUploadSigningCertificateRequest(SdkBaseModel):
    action: Literal["UploadSigningCertificate"] = Field(default="UploadSigningCertificate", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    user_name: Optional[str] = Field(default=UNSET, alias="UserName")
    """The name of the user the signing certificate is for. This parameter allows (through its regex pattern) a string
    of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of
    the following characters: _+=,.@-"""

    certificate_body: str = Field(alias="CertificateBody")
    r"""The contents of the signing certificate. The regex pattern used to validate this parameter is a string of
    characters consisting of the following: Any printable ASCII character ranging from the space character (\u0020)
    through the end of the ASCII character range The printable characters in the Basic Latin and Latin-1 Supplement
    character set (through \u00FF) The special characters tab (\u0009), line feed (\u000A), and carriage return
    (\u000D)"""


class ActionUploadSigningCertificateRequestDict(TypedDict):
    action: Literal["UploadSigningCertificate"]
    version: Literal["2010-05-08"]
    user_name: NotRequired[str]
    certificate_body: str
