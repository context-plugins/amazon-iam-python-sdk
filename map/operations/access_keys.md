<!-- Generated file — do not edit; regenerated with the SDK. -->

# AccessKeys — operations

Accessor: `client.access_keys` · Source: `amazon_iam/apis/access_keys.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.access_keys.create_access_key

- **Route**: `POST /?Action=CreateAccessKey`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_access_key(body: ActionCreateAccessKeyRequest | ActionCreateAccessKeyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateAccessKeyErrorBody]`
- **Error**: `CreateAccessKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateAccessKeyRequest` | `amazon_iam/models/action_create_access_key_request.py` |
| `ActionCreateAccessKeyRequestDict` | `amazon_iam/models/action_create_access_key_request.py` |
| `CreateAccessKeyErrorBody` | `amazon_iam/errors/create_access_key_error.py` |

### client.access_keys.delete_access_key

- **Route**: `POST /?Action=DeleteAccessKey`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_access_key(body: ActionDeleteAccessKeyRequest | ActionDeleteAccessKeyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteAccessKeyErrorBody]`
- **Error**: `DeleteAccessKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteAccessKeyRequest` | `amazon_iam/models/action_delete_access_key_request.py` |
| `ActionDeleteAccessKeyRequestDict` | `amazon_iam/models/action_delete_access_key_request.py` |
| `DeleteAccessKeyErrorBody` | `amazon_iam/errors/delete_access_key_error.py` |

### client.access_keys.list_access_keys

- **Route**: `POST /?Action=ListAccessKeys`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_access_keys(body: ActionListAccessKeysRequest | ActionListAccessKeysRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListAccessKeysErrorBody]`
- **Error**: `ListAccessKeysErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListAccessKeysRequest` | `amazon_iam/models/action_list_access_keys_request.py` |
| `ActionListAccessKeysRequestDict` | `amazon_iam/models/action_list_access_keys_request.py` |
| `ListAccessKeysErrorBody` | `amazon_iam/errors/list_access_keys_error.py` |

### client.access_keys.update_access_key

- **Route**: `POST /?Action=UpdateAccessKey`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_access_key(body: ActionUpdateAccessKeyRequest | ActionUpdateAccessKeyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateAccessKeyErrorBody]`
- **Error**: `UpdateAccessKeyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateAccessKeyRequest` | `amazon_iam/models/action_update_access_key_request.py` |
| `ActionUpdateAccessKeyRequestDict` | `amazon_iam/models/action_update_access_key_request.py` |
| `UpdateAccessKeyErrorBody` | `amazon_iam/errors/update_access_key_error.py` |

