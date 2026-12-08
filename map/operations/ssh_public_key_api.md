<!-- Generated file — do not edit; regenerated with the SDK. -->

# SshPublicKeyApi — operations

Accessor: `client.ssh_public_key_api` · Source: `amazon_iam/apis/ssh_public_key_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.ssh_public_key_api.delete_ssh_public_key

- **Route**: `POST /?Action=DeleteSSHPublicKey`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_ssh_public_key(body: ActionDeleteSshPublicKeyRequest | ActionDeleteSshPublicKeyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteSshPublicKeyErrorBody]`
- **Error**: `DeleteSshPublicKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteSshPublicKeyRequest` | `amazon_iam/models/action_delete_ssh_public_key_request.py` |
| `ActionDeleteSshPublicKeyRequestDict` | `amazon_iam/models/action_delete_ssh_public_key_request.py` |
| `DeleteSshPublicKeyErrorBody` | `amazon_iam/errors/delete_ssh_public_key_error.py` |

### client.ssh_public_key_api.get_ssh_public_key

- **Route**: `POST /?Action=GetSSHPublicKey`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_ssh_public_key(body: ActionGetSshPublicKeyRequest | ActionGetSshPublicKeyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetSshPublicKeyErrorBody]`
- **Error**: `GetSshPublicKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetSshPublicKeyRequest` | `amazon_iam/models/action_get_ssh_public_key_request.py` |
| `ActionGetSshPublicKeyRequestDict` | `amazon_iam/models/action_get_ssh_public_key_request.py` |
| `GetSshPublicKeyErrorBody` | `amazon_iam/errors/get_ssh_public_key_error.py` |

### client.ssh_public_key_api.list_ssh_public_keys

- **Route**: `POST /?Action=ListSSHPublicKeys`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_ssh_public_keys(body: ActionListSshPublicKeysRequest | ActionListSshPublicKeysRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListSshPublicKeysErrorBody]`
- **Error**: `ListSshPublicKeysErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListSshPublicKeysRequest` | `amazon_iam/models/action_list_ssh_public_keys_request.py` |
| `ActionListSshPublicKeysRequestDict` | `amazon_iam/models/action_list_ssh_public_keys_request.py` |
| `ListSshPublicKeysErrorBody` | `amazon_iam/errors/list_ssh_public_keys_error.py` |

### client.ssh_public_key_api.update_ssh_public_key

- **Route**: `POST /?Action=UpdateSSHPublicKey`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_ssh_public_key(body: ActionUpdateSshPublicKeyRequest | ActionUpdateSshPublicKeyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateSshPublicKeyErrorBody]`
- **Error**: `UpdateSshPublicKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateSshPublicKeyRequest` | `amazon_iam/models/action_update_ssh_public_key_request.py` |
| `ActionUpdateSshPublicKeyRequestDict` | `amazon_iam/models/action_update_ssh_public_key_request.py` |
| `UpdateSshPublicKeyErrorBody` | `amazon_iam/errors/update_ssh_public_key_error.py` |

