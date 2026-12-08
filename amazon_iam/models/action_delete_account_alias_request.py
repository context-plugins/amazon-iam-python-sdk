from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class ActionDeleteAccountAliasRequest(SdkBaseModel):
    action: Literal["DeleteAccountAlias"] = Field(default="DeleteAccountAlias", alias="Action")
    version: Literal["2010-05-08"] = Field(default="2010-05-08", alias="Version")
    account_alias: str = Field(alias="AccountAlias")
    """The name of the account alias to delete. This parameter allows (through its regex pattern) a string of characters
    consisting of lowercase letters, digits, and dashes. You cannot start or finish with a dash, nor can you have two
    dashes in a row."""


class ActionDeleteAccountAliasRequestDict(TypedDict):
    action: Literal["DeleteAccountAlias"]
    version: Literal["2010-05-08"]
    account_alias: str
