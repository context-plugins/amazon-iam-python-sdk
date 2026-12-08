<!-- Generated file — do not edit; regenerated with the SDK. -->

# InstanceProfileApi — operations

Accessor: `client.instance_profile_api` · Source: `amazon_iam/apis/instance_profile_api.py` · 7 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.instance_profile_api.create_instance_profile

- **Route**: `POST /?Action=CreateInstanceProfile`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_instance_profile(body: ActionCreateInstanceProfileRequest | ActionCreateInstanceProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateInstanceProfileErrorBody]`
- **Error**: `CreateInstanceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateInstanceProfileRequest` | `amazon_iam/models/action_create_instance_profile_request.py` |
| `ActionCreateInstanceProfileRequestDict` | `amazon_iam/models/action_create_instance_profile_request.py` |
| `CreateInstanceProfileErrorBody` | `amazon_iam/errors/create_instance_profile_error.py` |

### client.instance_profile_api.delete_instance_profile

- **Route**: `POST /?Action=DeleteInstanceProfile`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_instance_profile(body: ActionDeleteInstanceProfileRequest | ActionDeleteInstanceProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteInstanceProfileErrorBody]`
- **Error**: `DeleteInstanceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteInstanceProfileRequest` | `amazon_iam/models/action_delete_instance_profile_request.py` |
| `ActionDeleteInstanceProfileRequestDict` | `amazon_iam/models/action_delete_instance_profile_request.py` |
| `DeleteInstanceProfileErrorBody` | `amazon_iam/errors/delete_instance_profile_error.py` |

### client.instance_profile_api.get_instance_profile

- **Route**: `POST /?Action=GetInstanceProfile`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_instance_profile(body: ActionGetInstanceProfileRequest | ActionGetInstanceProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetInstanceProfileErrorBody]`
- **Error**: `GetInstanceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetInstanceProfileRequest` | `amazon_iam/models/action_get_instance_profile_request.py` |
| `ActionGetInstanceProfileRequestDict` | `amazon_iam/models/action_get_instance_profile_request.py` |
| `GetInstanceProfileErrorBody` | `amazon_iam/errors/get_instance_profile_error.py` |

### client.instance_profile_api.list_instance_profiles

- **Route**: `POST /?Action=ListInstanceProfiles`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_instance_profiles(body: ActionListInstanceProfilesRequest | ActionListInstanceProfilesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListInstanceProfilesErrorBody]`
- **Error**: `ListInstanceProfilesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListInstanceProfilesRequest` | `amazon_iam/models/action_list_instance_profiles_request.py` |
| `ActionListInstanceProfilesRequestDict` | `amazon_iam/models/action_list_instance_profiles_request.py` |
| `ListInstanceProfilesErrorBody` | `amazon_iam/errors/list_instance_profiles_error.py` |

### client.instance_profile_api.list_instance_profiles_for_role

- **Route**: `POST /?Action=ListInstanceProfilesForRole`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_instance_profiles_for_role(body: ActionListInstanceProfilesForRoleRequest | ActionListInstanceProfilesForRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListInstanceProfilesForRoleErrorBody]`
- **Error**: `ListInstanceProfilesForRoleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListInstanceProfilesForRoleRequest` | `amazon_iam/models/action_list_instance_profiles_for_role_request.py` |
| `ActionListInstanceProfilesForRoleRequestDict` | `amazon_iam/models/action_list_instance_profiles_for_role_request.py` |
| `ListInstanceProfilesForRoleErrorBody` | `amazon_iam/errors/list_instance_profiles_for_role_error.py` |

### client.instance_profile_api.tag_instance_profile

- **Route**: `POST /?Action=TagInstanceProfile`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_instance_profile(body: ActionTagInstanceProfileRequest | ActionTagInstanceProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagInstanceProfileErrorBody]`
- **Error**: `TagInstanceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionTagInstanceProfileRequest` | `amazon_iam/models/action_tag_instance_profile_request.py` |
| `ActionTagInstanceProfileRequestDict` | `amazon_iam/models/action_tag_instance_profile_request.py` |
| `TagInstanceProfileErrorBody` | `amazon_iam/errors/tag_instance_profile_error.py` |

### client.instance_profile_api.untag_instance_profile

- **Route**: `POST /?Action=UntagInstanceProfile`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_instance_profile(body: ActionUntagInstanceProfileRequest | ActionUntagInstanceProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagInstanceProfileErrorBody]`
- **Error**: `UntagInstanceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUntagInstanceProfileRequest` | `amazon_iam/models/action_untag_instance_profile_request.py` |
| `ActionUntagInstanceProfileRequestDict` | `amazon_iam/models/action_untag_instance_profile_request.py` |
| `UntagInstanceProfileErrorBody` | `amazon_iam/errors/untag_instance_profile_error.py` |

