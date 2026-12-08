<!-- Generated file — do not edit; regenerated with the SDK. -->

# Groups — operations

Accessor: `client.groups` · Source: `amazon_iam/apis/groups.py` · 8 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.groups.add_user_to_group

- **Route**: `POST /?Action=AddUserToGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def add_user_to_group(body: ActionAddUserToGroupRequest | ActionAddUserToGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AddUserToGroupErrorBody]`
- **Error**: `AddUserToGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAddUserToGroupRequest` | `amazon_iam/models/action_add_user_to_group_request.py` |
| `ActionAddUserToGroupRequestDict` | `amazon_iam/models/action_add_user_to_group_request.py` |
| `AddUserToGroupErrorBody` | `amazon_iam/errors/add_user_to_group_error.py` |

### client.groups.create_group

- **Route**: `POST /?Action=CreateGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def create_group(body: ActionCreateGroupRequest | ActionCreateGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, CreateGroupErrorBody]`
- **Error**: `CreateGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionCreateGroupRequest` | `amazon_iam/models/action_create_group_request.py` |
| `ActionCreateGroupRequestDict` | `amazon_iam/models/action_create_group_request.py` |
| `CreateGroupErrorBody` | `amazon_iam/errors/create_group_error.py` |

### client.groups.delete_group

- **Route**: `POST /?Action=DeleteGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_group(body: ActionDeleteGroupRequest | ActionDeleteGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteGroupErrorBody]`
- **Error**: `DeleteGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteGroupRequest` | `amazon_iam/models/action_delete_group_request.py` |
| `ActionDeleteGroupRequestDict` | `amazon_iam/models/action_delete_group_request.py` |
| `DeleteGroupErrorBody` | `amazon_iam/errors/delete_group_error.py` |

### client.groups.get_group

- **Route**: `POST /?Action=GetGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_group(body: ActionGetGroupRequest | ActionGetGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetGroupErrorBody]`
- **Error**: `GetGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetGroupRequest` | `amazon_iam/models/action_get_group_request.py` |
| `ActionGetGroupRequestDict` | `amazon_iam/models/action_get_group_request.py` |
| `GetGroupErrorBody` | `amazon_iam/errors/get_group_error.py` |

### client.groups.list_groups

- **Route**: `POST /?Action=ListGroups`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_groups(body: ActionListGroupsRequest | ActionListGroupsRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListGroupsErrorBody]`
- **Error**: `ListGroupsErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListGroupsRequest` | `amazon_iam/models/action_list_groups_request.py` |
| `ActionListGroupsRequestDict` | `amazon_iam/models/action_list_groups_request.py` |
| `ListGroupsErrorBody` | `amazon_iam/errors/list_groups_error.py` |

### client.groups.list_groups_for_user

- **Route**: `POST /?Action=ListGroupsForUser`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_groups_for_user(body: ActionListGroupsForUserRequest | ActionListGroupsForUserRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListGroupsForUserErrorBody]`
- **Error**: `ListGroupsForUserErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListGroupsForUserRequest` | `amazon_iam/models/action_list_groups_for_user_request.py` |
| `ActionListGroupsForUserRequestDict` | `amazon_iam/models/action_list_groups_for_user_request.py` |
| `ListGroupsForUserErrorBody` | `amazon_iam/errors/list_groups_for_user_error.py` |

### client.groups.remove_user_from_group

- **Route**: `POST /?Action=RemoveUserFromGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def remove_user_from_group(body: ActionRemoveUserFromGroupRequest | ActionRemoveUserFromGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, RemoveUserFromGroupErrorBody]`
- **Error**: `RemoveUserFromGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionRemoveUserFromGroupRequest` | `amazon_iam/models/action_remove_user_from_group_request.py` |
| `ActionRemoveUserFromGroupRequestDict` | `amazon_iam/models/action_remove_user_from_group_request.py` |
| `RemoveUserFromGroupErrorBody` | `amazon_iam/errors/remove_user_from_group_error.py` |

### client.groups.update_group

- **Route**: `POST /?Action=UpdateGroup`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def update_group(body: ActionUpdateGroupRequest | ActionUpdateGroupRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, UpdateGroupErrorBody]`
- **Error**: `UpdateGroupErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionUpdateGroupRequest` | `amazon_iam/models/action_update_group_request.py` |
| `ActionUpdateGroupRequestDict` | `amazon_iam/models/action_update_group_request.py` |
| `UpdateGroupErrorBody` | `amazon_iam/errors/update_group_error.py` |

