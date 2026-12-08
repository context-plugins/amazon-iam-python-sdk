from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .password_policy import PasswordPolicy, PasswordPolicyDict


class GetAccountPasswordPolicyResponse(SdkBaseModel):
    password_policy: PasswordPolicy = Field(alias="PasswordPolicy")


class GetAccountPasswordPolicyResponseDict(TypedDict):
    password_policy: PasswordPolicyDict
