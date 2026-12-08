<!-- Generated file — do not edit; regenerated with the SDK. -->

# Roles — operations

Accessor: `client.roles` · Source: `amazon_iam/apis/roles.py` · 10 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.roles.add_role_to_instance_profile

- **Route**: `POST /?Action=AddRoleToInstanceProfile`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def add_role_to_instance_profile(body: ActionAddRoleToInstanceProfileRequest | ActionAddRoleToInstanceProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddRoleToInstanceProfileErrorBody]`
- **Error**: `AddRoleToInstanceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAddRoleToInstanceProfileRequest` | `amazon_iam/models/action_add_role_to_instance_profile_request.py` |
| `ActionAddRoleToInstanceProfileRequestDict` | `amazon_iam/models/action_add_role_to_instance_profile_request.py` |
| `AddRoleToInstanceProfileErrorBody` | `amazon_iam/errors/add_role_to_instance_profile_error.py` |

### client.roles.assume_role2

- **Route**: `POST /?Action=AssumeRole`
- **Auth**: `sigv4`
- **Server**: `secondary`
- **Signature**: `def assume_role2(body: ActionAssumeRoleRequest | ActionAssumeRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AssumeRole2ErrorBody]`
- **Error**: `AssumeRole2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 403, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAssumeRoleRequest` | `amazon_iam/models/action_assume_role_request.py` |
| `ActionAssumeRoleRequestDict` | `amazon_iam/models/action_assume_role_request.py` |
| `AssumeRole2ErrorBody` | `amazon_iam/errors/assume_role2_error.py` |

### client.roles.create_role

- **Route**: `POST /?Action=CreateRole`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_role(body: ActionCreateRoleRequest | ActionCreateRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateRoleErrorBody]`
- **Error**: `CreateRoleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateRoleRequest` | `amazon_iam/models/action_create_role_request.py` |
| `ActionCreateRoleRequestDict` | `amazon_iam/models/action_create_role_request.py` |
| `CreateRoleErrorBody` | `amazon_iam/errors/create_role_error.py` |

### client.roles.delete_role

- **Route**: `POST /?Action=DeleteRole`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_role(body: ActionDeleteRoleRequest | ActionDeleteRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRoleErrorBody]`
- **Error**: `DeleteRoleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteRoleRequest` | `amazon_iam/models/action_delete_role_request.py` |
| `ActionDeleteRoleRequestDict` | `amazon_iam/models/action_delete_role_request.py` |
| `DeleteRoleErrorBody` | `amazon_iam/errors/delete_role_error.py` |

### client.roles.get_role

- **Route**: `POST /?Action=GetRole`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_role(body: ActionGetRoleRequest | ActionGetRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRoleErrorBody]`
- **Error**: `GetRoleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetRoleRequest` | `amazon_iam/models/action_get_role_request.py` |
| `ActionGetRoleRequestDict` | `amazon_iam/models/action_get_role_request.py` |
| `GetRoleErrorBody` | `amazon_iam/errors/get_role_error.py` |

### client.roles.list_roles

- **Route**: `POST /?Action=ListRoles`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_roles(body: ActionListRolesRequest | ActionListRolesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRolesErrorBody]`
- **Error**: `ListRolesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListRolesRequest` | `amazon_iam/models/action_list_roles_request.py` |
| `ActionListRolesRequestDict` | `amazon_iam/models/action_list_roles_request.py` |
| `ListRolesErrorBody` | `amazon_iam/errors/list_roles_error.py` |

### client.roles.remove_role_from_instance_profile

- **Route**: `POST /?Action=RemoveRoleFromInstanceProfile`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def remove_role_from_instance_profile(body: ActionRemoveRoleFromInstanceProfileRequest | ActionRemoveRoleFromInstanceProfileRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveRoleFromInstanceProfileErrorBody]`
- **Error**: `RemoveRoleFromInstanceProfileErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRemoveRoleFromInstanceProfileRequest` | `amazon_iam/models/action_remove_role_from_instance_profile_request.py` |
| `ActionRemoveRoleFromInstanceProfileRequestDict` | `amazon_iam/models/action_remove_role_from_instance_profile_request.py` |
| `RemoveRoleFromInstanceProfileErrorBody` | `amazon_iam/errors/remove_role_from_instance_profile_error.py` |

### client.roles.tag_role

- **Route**: `POST /?Action=TagRole`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_role(body: ActionTagRoleRequest | ActionTagRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagRoleErrorBody]`
- **Error**: `TagRoleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionTagRoleRequest` | `amazon_iam/models/action_tag_role_request.py` |
| `ActionTagRoleRequestDict` | `amazon_iam/models/action_tag_role_request.py` |
| `TagRoleErrorBody` | `amazon_iam/errors/tag_role_error.py` |

### client.roles.untag_role

- **Route**: `POST /?Action=UntagRole`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_role(body: ActionUntagRoleRequest | ActionUntagRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagRoleErrorBody]`
- **Error**: `UntagRoleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUntagRoleRequest` | `amazon_iam/models/action_untag_role_request.py` |
| `ActionUntagRoleRequestDict` | `amazon_iam/models/action_untag_role_request.py` |
| `UntagRoleErrorBody` | `amazon_iam/errors/untag_role_error.py` |

### client.roles.update_role

- **Route**: `POST /?Action=UpdateRole`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_role(body: ActionUpdateRoleRequest | ActionUpdateRoleRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateRoleErrorBody]`
- **Error**: `UpdateRoleErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateRoleRequest` | `amazon_iam/models/action_update_role_request.py` |
| `ActionUpdateRoleRequestDict` | `amazon_iam/models/action_update_role_request.py` |
| `UpdateRoleErrorBody` | `amazon_iam/errors/update_role_error.py` |

