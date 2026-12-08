from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import SdkBaseModel


class CreateAccountAliasRequest(SdkBaseModel):
    account_alias: str = Field(alias="AccountAlias")
    """The account alias to create. This parameter allows (through its regex pattern) a string of characters consisting
    of lowercase letters, digits, and dashes. You cannot start or finish with a dash, nor can you have two dashes in a
    row."""


class CreateAccountAliasRequestDict(TypedDict):
    account_alias: str
