<!-- Generated file — do not edit; regenerated with the SDK. -->

# AccountPasswordPolicy — operations

Accessor: `client.account_password_policy` · Source: `amazon_iam/apis/account_password_policy.py` · 3 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.account_password_policy.delete_account_password_policy

- **Route**: `POST /?Action=DeleteAccountPasswordPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_account_password_policy(body: ActionDeleteAccountPasswordPolicyRequest | ActionDeleteAccountPasswordPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAccountPasswordPolicyErrorBody]`
- **Error**: `DeleteAccountPasswordPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteAccountPasswordPolicyRequest` | `amazon_iam/models/action_delete_account_password_policy_request.py` |
| `ActionDeleteAccountPasswordPolicyRequestDict` | `amazon_iam/models/action_delete_account_password_policy_request.py` |
| `DeleteAccountPasswordPolicyErrorBody` | `amazon_iam/errors/delete_account_password_policy_error.py` |

### client.account_password_policy.get_account_password_policy

- **Route**: `POST /?Action=GetAccountPasswordPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_account_password_policy(body: ActionGetAccountPasswordPolicyRequest | ActionGetAccountPasswordPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetAccountPasswordPolicyErrorBody]`
- **Error**: `GetAccountPasswordPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetAccountPasswordPolicyRequest` | `amazon_iam/models/action_get_account_password_policy_request.py` |
| `ActionGetAccountPasswordPolicyRequestDict` | `amazon_iam/models/action_get_account_password_policy_request.py` |
| `GetAccountPasswordPolicyErrorBody` | `amazon_iam/errors/get_account_password_policy_error.py` |

### client.account_password_policy.update_account_password_policy

- **Route**: `POST /?Action=UpdateAccountPasswordPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_account_password_policy(body: ActionUpdateAccountPasswordPolicyRequest | ActionUpdateAccountPasswordPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAccountPasswordPolicyErrorBody]`
- **Error**: `UpdateAccountPasswordPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateAccountPasswordPolicyRequest` | `amazon_iam/models/action_update_account_password_policy_request.py` |
| `ActionUpdateAccountPasswordPolicyRequestDict` | `amazon_iam/models/action_update_account_password_policy_request.py` |
| `UpdateAccountPasswordPolicyErrorBody` | `amazon_iam/errors/update_account_password_policy_error.py` |

