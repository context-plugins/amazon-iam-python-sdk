<!-- Generated file — do not edit; regenerated with the SDK. -->

# Users — operations

Accessor: `client.users` · Source: `amazon_iam/apis/users.py` · 9 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.users.add_user_to_group2

- **Route**: `POST /?Action=AddUserToGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def add_user_to_group2(body: ActionAddUserToGroupRequest | ActionAddUserToGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddUserToGroup2ErrorBody]`
- **Error**: `AddUserToGroup2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAddUserToGroupRequest` | `amazon_iam/models/action_add_user_to_group_request.py` |
| `ActionAddUserToGroupRequestDict` | `amazon_iam/models/action_add_user_to_group_request.py` |
| `AddUserToGroup2ErrorBody` | `amazon_iam/errors/add_user_to_group2_error.py` |

### client.users.create_user

- **Route**: `POST /?Action=CreateUser`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_user(body: ActionCreateUserRequest | ActionCreateUserRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateUserErrorBody]`
- **Error**: `CreateUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateUserRequest` | `amazon_iam/models/action_create_user_request.py` |
| `ActionCreateUserRequestDict` | `amazon_iam/models/action_create_user_request.py` |
| `CreateUserErrorBody` | `amazon_iam/errors/create_user_error.py` |

### client.users.delete_user

- **Route**: `POST /?Action=DeleteUser`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_user(body: ActionDeleteUserRequest | ActionDeleteUserRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteUserErrorBody]`
- **Error**: `DeleteUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteUserRequest` | `amazon_iam/models/action_delete_user_request.py` |
| `ActionDeleteUserRequestDict` | `amazon_iam/models/action_delete_user_request.py` |
| `DeleteUserErrorBody` | `amazon_iam/errors/delete_user_error.py` |

### client.users.get_user

- **Route**: `POST /?Action=GetUser`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_user(body: ActionGetUserRequest | ActionGetUserRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetUserErrorBody]`
- **Error**: `GetUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetUserRequest` | `amazon_iam/models/action_get_user_request.py` |
| `ActionGetUserRequestDict` | `amazon_iam/models/action_get_user_request.py` |
| `GetUserErrorBody` | `amazon_iam/errors/get_user_error.py` |

### client.users.list_users

- **Route**: `POST /?Action=ListUsers`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_users(body: ActionListUsersRequest | ActionListUsersRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListUsersErrorBody]`
- **Error**: `ListUsersErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListUsersRequest` | `amazon_iam/models/action_list_users_request.py` |
| `ActionListUsersRequestDict` | `amazon_iam/models/action_list_users_request.py` |
| `ListUsersErrorBody` | `amazon_iam/errors/list_users_error.py` |

### client.users.remove_user_from_group2

- **Route**: `POST /?Action=RemoveUserFromGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def remove_user_from_group2(body: ActionRemoveUserFromGroupRequest | ActionRemoveUserFromGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveUserFromGroup2ErrorBody]`
- **Error**: `RemoveUserFromGroup2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRemoveUserFromGroupRequest` | `amazon_iam/models/action_remove_user_from_group_request.py` |
| `ActionRemoveUserFromGroupRequestDict` | `amazon_iam/models/action_remove_user_from_group_request.py` |
| `RemoveUserFromGroup2ErrorBody` | `amazon_iam/errors/remove_user_from_group2_error.py` |

### client.users.tag_user

- **Route**: `POST /?Action=TagUser`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def tag_user(body: ActionTagUserRequest | ActionTagUserRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, TagUserErrorBody]`
- **Error**: `TagUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionTagUserRequest` | `amazon_iam/models/action_tag_user_request.py` |
| `ActionTagUserRequestDict` | `amazon_iam/models/action_tag_user_request.py` |
| `TagUserErrorBody` | `amazon_iam/errors/tag_user_error.py` |

### client.users.untag_user

- **Route**: `POST /?Action=UntagUser`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def untag_user(body: ActionUntagUserRequest | ActionUntagUserRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UntagUserErrorBody]`
- **Error**: `UntagUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUntagUserRequest` | `amazon_iam/models/action_untag_user_request.py` |
| `ActionUntagUserRequestDict` | `amazon_iam/models/action_untag_user_request.py` |
| `UntagUserErrorBody` | `amazon_iam/errors/untag_user_error.py` |

### client.users.update_user

- **Route**: `POST /?Action=UpdateUser`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_user(body: ActionUpdateUserRequest | ActionUpdateUserRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateUserErrorBody]`
- **Error**: `UpdateUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateUserRequest` | `amazon_iam/models/action_update_user_request.py` |
| `ActionUpdateUserRequestDict` | `amazon_iam/models/action_update_user_request.py` |
| `UpdateUserErrorBody` | `amazon_iam/errors/update_user_error.py` |

