<!-- Generated file — do not edit; regenerated with the SDK. -->

# RolePolicy — operations

Accessor: `client.role_policy` · Source: `amazon_iam/apis/role_policy.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.role_policy.attach_role_policy2

- **Route**: `POST /?Action=AttachRolePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_role_policy2(body: ActionAttachRolePolicyRequest | ActionAttachRolePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachRolePolicy2ErrorBody]`
- **Error**: `AttachRolePolicy2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAttachRolePolicyRequest` | `amazon_iam/models/action_attach_role_policy_request.py` |
| `ActionAttachRolePolicyRequestDict` | `amazon_iam/models/action_attach_role_policy_request.py` |
| `AttachRolePolicy2ErrorBody` | `amazon_iam/errors/attach_role_policy2_error.py` |

### client.role_policy.delete_role_policy

- **Route**: `POST /?Action=DeleteRolePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_role_policy(body: ActionDeleteRolePolicyRequest | ActionDeleteRolePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteRolePolicyErrorBody]`
- **Error**: `DeleteRolePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteRolePolicyRequest` | `amazon_iam/models/action_delete_role_policy_request.py` |
| `ActionDeleteRolePolicyRequestDict` | `amazon_iam/models/action_delete_role_policy_request.py` |
| `DeleteRolePolicyErrorBody` | `amazon_iam/errors/delete_role_policy_error.py` |

### client.role_policy.detach_role_policy2

- **Route**: `POST /?Action=DetachRolePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_role_policy2(body: ActionDetachRolePolicyRequest | ActionDetachRolePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachRolePolicy2ErrorBody]`
- **Error**: `DetachRolePolicy2ErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDetachRolePolicyRequest` | `amazon_iam/models/action_detach_role_policy_request.py` |
| `ActionDetachRolePolicyRequestDict` | `amazon_iam/models/action_detach_role_policy_request.py` |
| `DetachRolePolicy2ErrorBody` | `amazon_iam/errors/detach_role_policy2_error.py` |

### client.role_policy.get_role_policy

- **Route**: `POST /?Action=GetRolePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_role_policy(body: ActionGetRolePolicyRequest | ActionGetRolePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetRolePolicyErrorBody]`
- **Error**: `GetRolePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetRolePolicyRequest` | `amazon_iam/models/action_get_role_policy_request.py` |
| `ActionGetRolePolicyRequestDict` | `amazon_iam/models/action_get_role_policy_request.py` |
| `GetRolePolicyErrorBody` | `amazon_iam/errors/get_role_policy_error.py` |

### client.role_policy.list_role_policies

- **Route**: `POST /?Action=ListRolePolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_role_policies(body: ActionListRolePoliciesRequest | ActionListRolePoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListRolePoliciesErrorBody]`
- **Error**: `ListRolePoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListRolePoliciesRequest` | `amazon_iam/models/action_list_role_policies_request.py` |
| `ActionListRolePoliciesRequestDict` | `amazon_iam/models/action_list_role_policies_request.py` |
| `ListRolePoliciesErrorBody` | `amazon_iam/errors/list_role_policies_error.py` |

### client.role_policy.put_role_policy

- **Route**: `POST /?Action=PutRolePolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_role_policy(body: ActionPutRolePolicyRequest | ActionPutRolePolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutRolePolicyErrorBody]`
- **Error**: `PutRolePolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionPutRolePolicyRequest` | `amazon_iam/models/action_put_role_policy_request.py` |
| `ActionPutRolePolicyRequestDict` | `amazon_iam/models/action_put_role_policy_request.py` |
| `PutRolePolicyErrorBody` | `amazon_iam/errors/put_role_policy_error.py` |

