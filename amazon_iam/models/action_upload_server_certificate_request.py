from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_model import TagModel, TagModelDict


class ActionUploadServerCertificateRequest(SdkBaseModel):
    action: Literal["UploadServerCertificate"] = Field(default="UploadServerCertificate", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    path: Optional[str] = Field(default=UNSET, alias="Path")
    r"""The path for the server certificate. For more information about paths, see IAM identifiers in the IAM User
    Guide. This parameter is optional. If it is not included, it defaults to a slash (/). This parameter allows (through
    its regex pattern) a string of characters consisting of either a forward slash (/) by itself or a string that must
    begin and end with forward slashes. In addition, it can contain any ASCII character from the ! (\u0021) through the
    DEL character (\u007F), including most punctuation characters, digits, and upper and lowercased letters. If you are
    uploading a server certificat"""

    server_certificate_name: str = Field(alias="ServerCertificateName")
    """The name for the server certificate. Do not include the path in this value. The name of the certificate cannot
    contain any spaces. This parameter allows (through its regex pattern) a string of characters consisting of upper and
    lowercase alphanumeric characters with no spaces. You can also include any of the following characters: _+=,.@-"""

    certificate_body: str = Field(alias="CertificateBody")
    r"""The contents of the public key certificate in PEM-encoded format. The regex pattern used to validate this
    parameter is a string of characters consisting of the following: Any printable ASCII character ranging from the
    space character (\u0020) through the end of the ASCII character range The printable characters in the Basic Latin
    and Latin-1 Supplement character set (through \u00FF) The special characters tab (\u0009), line feed (\u000A), and
    carriage return (\u000D)"""

    private_key: str = Field(alias="PrivateKey")
    r"""The contents of the private key in PEM-encoded format. The regex pattern used to validate this parameter is a
    string of characters consisting of the following: Any printable ASCII character ranging from the space character
    (\u0020) through the end of the ASCII character range The printable characters in the Basic Latin and Latin-1
    Supplement character set (through \u00FF) The special characters tab (\u0009), line feed (\u000A), and carriage
    return (\u000D)"""

    certificate_chain: Optional[str] = Field(default=UNSET, alias="CertificateChain")
    r"""The contents of the certificate chain. This is typically a concatenation of the PEM-encoded public key
    certificates of the chain. The regex pattern used to validate this parameter is a string of characters consisting of
    the following: Any printable ASCII character ranging from the space character (\u0020) through the end of the ASCII
    character range The printable characters in the Basic Latin and Latin-1 Supplement character set (through \u00FF)
    The special characters tab (\u0009), line feed (\u000A), and carriage return (\u000D)"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A list of tags that you want to attach to the new IAM server certificate resource. Each tag consists of a key
    name and an associated value. For more information about tagging, see Tagging IAM resources in the IAM User Guide.
    If any one of the tags is invalid or if you exceed the allowed maximum number of tags, then the entire request fails
    and the resource is not created."""


class ActionUploadServerCertificateRequestDict(TypedDict):
    action: Literal["UploadServerCertificate"]
    version: Literal["2010-05-08"]
    path: NotRequired[str]
    server_certificate_name: str
    certificate_body: str
    private_key: str
    certificate_chain: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
