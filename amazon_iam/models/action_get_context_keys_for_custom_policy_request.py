from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionGetContextKeysForCustomPolicyRequest(SdkBaseModel):
    action: Literal["GetContextKeysForCustomPolicy"] = Field(default="GetContextKeysForCustomPolicy", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    policy_input_list: list[str] = Field(alias="PolicyInputList")
    r"""A list of policies for which you want the list of context keys referenced in those policies. Each document is
    specified as a string containing the complete, valid JSON text of an IAM policy. The regex pattern used to validate
    this parameter is a string of characters consisting of the following: Any printable ASCII character ranging from the
    space character (\u0020) through the end of the ASCII character range The printable characters in the Basic Latin
    and Latin-1 Supplement character set (through \u00FF) The special characters tab (\u0009), line feed (\u000A), and
    carriage return (\u000D)"""


class ActionGetContextKeysForCustomPolicyRequestDict(TypedDict):
    action: Literal["GetContextKeysForCustomPolicy"]
    version: Literal["2010-05-08"]
    policy_input_list: list[str]
