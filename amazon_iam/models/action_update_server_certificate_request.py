from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionUpdateServerCertificateRequest(SdkBaseModel):
    action: Literal["UpdateServerCertificate"] = Field(default="UpdateServerCertificate", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    server_certificate_name: str = Field(alias="ServerCertificateName")
    """The name of the server certificate that you want to update. This parameter allows (through its regex pattern) a
    string of characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include
    any of the following characters: _+=,.@-"""

    new_path: Optional[str] = Field(default=UNSET, alias="NewPath")
    r"""The new path for the server certificate. Include this only if you are updating the server certificate's path.
    This parameter allows (through its regex pattern) a string of characters consisting of either a forward slash (/) by
    itself or a string that must begin and end with forward slashes. In addition, it can contain any ASCII character
    from the ! (\u0021) through the DEL character (\u007F), including most punctuation characters, digits, and upper and
    lowercased letters."""

    new_server_certificate_name: Optional[str] = Field(default=UNSET, alias="NewServerCertificateName")
    """The new name for the server certificate. Include this only if you are updating the server certificate's name. The
    name of the certificate cannot contain any spaces. This parameter allows (through its regex pattern) a string of
    characters consisting of upper and lowercase alphanumeric characters with no spaces. You can also include any of the
    following characters: _+=,.@-"""


class ActionUpdateServerCertificateRequestDict(TypedDict):
    action: Literal["UpdateServerCertificate"]
    version: Literal["2010-05-08"]
    server_certificate_name: str
    new_path: NotRequired[str]
    new_server_certificate_name: NotRequired[str]
