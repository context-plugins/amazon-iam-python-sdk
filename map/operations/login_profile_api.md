<!-- Generated file — do not edit; regenerated with the SDK. -->

# LoginProfileApi — operations

Accessor: `client.login_profile_api` · Source: `amazon_iam/apis/login_profile_api.py` · 4 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.login_profile_api.create_login_profile

- **Route**: `POST /?Action=CreateLoginProfile`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_login_profile(body: ActionCreateLoginProfileRequest | ActionCreateLoginProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateLoginProfileErrorBody]`
- **Error**: `CreateLoginProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateLoginProfileRequest` | `amazon_iam/models/action_create_login_profile_request.py` |
| `ActionCreateLoginProfileRequestDict` | `amazon_iam/models/action_create_login_profile_request.py` |
| `CreateLoginProfileErrorBody` | `amazon_iam/errors/create_login_profile_error.py` |

### client.login_profile_api.delete_login_profile

- **Route**: `POST /?Action=DeleteLoginProfile`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_login_profile(body: ActionDeleteLoginProfileRequest | ActionDeleteLoginProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteLoginProfileErrorBody]`
- **Error**: `DeleteLoginProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteLoginProfileRequest` | `amazon_iam/models/action_delete_login_profile_request.py` |
| `ActionDeleteLoginProfileRequestDict` | `amazon_iam/models/action_delete_login_profile_request.py` |
| `DeleteLoginProfileErrorBody` | `amazon_iam/errors/delete_login_profile_error.py` |

### client.login_profile_api.get_login_profile

- **Route**: `POST /?Action=GetLoginProfile`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_login_profile(body: ActionGetLoginProfileRequest | ActionGetLoginProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetLoginProfileErrorBody]`
- **Error**: `GetLoginProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetLoginProfileRequest` | `amazon_iam/models/action_get_login_profile_request.py` |
| `ActionGetLoginProfileRequestDict` | `amazon_iam/models/action_get_login_profile_request.py` |
| `GetLoginProfileErrorBody` | `amazon_iam/errors/get_login_profile_error.py` |

### client.login_profile_api.update_login_profile

- **Route**: `POST /?Action=UpdateLoginProfile`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_login_profile(body: ActionUpdateLoginProfileRequest | ActionUpdateLoginProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateLoginProfileErrorBody]`
- **Error**: `UpdateLoginProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateLoginProfileRequest` | `amazon_iam/models/action_update_login_profile_request.py` |
| `ActionUpdateLoginProfileRequestDict` | `amazon_iam/models/action_update_login_profile_request.py` |
| `UpdateLoginProfileErrorBody` | `amazon_iam/errors/update_login_profile_error.py` |

