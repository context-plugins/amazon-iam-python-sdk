<!-- Generated file — do not edit; regenerated with the SDK. -->

# GroupPolicy — operations

Accessor: `client.group_policy` · Source: `amazon_iam/apis/group_policy.py` · 6 operations

Each `###` block is one operation and assumes `sdk-map.md` is loaded: blocks omit what its invariants table covers and are otherwise self-contained, so chunk at block level. Signatures are the sync parsed spelling; the async and raw spellings take the same parameter names, the async ones typing `request_options` as `AsyncRequestOptionsOrDict` (see sdk-map.md). **Type sources** names the module declaring each type an operation mentions, so resolving a body, return or error payload is a lookup rather than a search; the runtime types `RawError` and `ApiResult` are excluded.

### client.group_policy.attach_group_policy

- **Route**: `POST /?Action=AttachGroupPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def attach_group_policy(body: ActionAttachGroupPolicyRequest | ActionAttachGroupPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, AttachGroupPolicyErrorBody]`
- **Error**: `AttachGroupPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionAttachGroupPolicyRequest` | `amazon_iam/models/action_attach_group_policy_request.py` |
| `ActionAttachGroupPolicyRequestDict` | `amazon_iam/models/action_attach_group_policy_request.py` |
| `AttachGroupPolicyErrorBody` | `amazon_iam/errors/attach_group_policy_error.py` |

### client.group_policy.delete_group_policy

- **Route**: `POST /?Action=DeleteGroupPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def delete_group_policy(body: ActionDeleteGroupPolicyRequest | ActionDeleteGroupPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DeleteGroupPolicyErrorBody]`
- **Error**: `DeleteGroupPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDeleteGroupPolicyRequest` | `amazon_iam/models/action_delete_group_policy_request.py` |
| `ActionDeleteGroupPolicyRequestDict` | `amazon_iam/models/action_delete_group_policy_request.py` |
| `DeleteGroupPolicyErrorBody` | `amazon_iam/errors/delete_group_policy_error.py` |

### client.group_policy.detach_group_policy

- **Route**: `POST /?Action=DetachGroupPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def detach_group_policy(body: ActionDetachGroupPolicyRequest | ActionDetachGroupPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, DetachGroupPolicyErrorBody]`
- **Error**: `DetachGroupPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionDetachGroupPolicyRequest` | `amazon_iam/models/action_detach_group_policy_request.py` |
| `ActionDetachGroupPolicyRequestDict` | `amazon_iam/models/action_detach_group_policy_request.py` |
| `DetachGroupPolicyErrorBody` | `amazon_iam/errors/detach_group_policy_error.py` |

### client.group_policy.get_group_policy

- **Route**: `POST /?Action=GetGroupPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def get_group_policy(body: ActionGetGroupPolicyRequest | ActionGetGroupPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, GetGroupPolicyErrorBody]`
- **Error**: `GetGroupPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionGetGroupPolicyRequest` | `amazon_iam/models/action_get_group_policy_request.py` |
| `ActionGetGroupPolicyRequestDict` | `amazon_iam/models/action_get_group_policy_request.py` |
| `GetGroupPolicyErrorBody` | `amazon_iam/errors/get_group_policy_error.py` |

### client.group_policy.list_group_policies

- **Route**: `POST /?Action=ListGroupPolicies`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def list_group_policies(body: ActionListGroupPoliciesRequest | ActionListGroupPoliciesRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, ListGroupPoliciesErrorBody]`
- **Error**: `ListGroupPoliciesErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [404, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionListGroupPoliciesRequest` | `amazon_iam/models/action_list_group_policies_request.py` |
| `ActionListGroupPoliciesRequestDict` | `amazon_iam/models/action_list_group_policies_request.py` |
| `ListGroupPoliciesErrorBody` | `amazon_iam/errors/list_group_policies_error.py` |

### client.group_policy.put_group_policy

- **Route**: `POST /?Action=PutGroupPolicy`
- **Auth**: `sigv4`
- **Server**: `default`
- **Signature**: `def put_group_policy(body: ActionPutGroupPolicyRequest | ActionPutGroupPolicyRequestDict, *, request_options: RequestOptionsOrDict | None = None)`
  - required, positional: `body`
- **Params**: `body` — form field
- **Returns (parsed)**: `None`
- **Returns (raw)**: `ApiResult[None, PutGroupPolicyErrorBody]`
- **Error**: `PutGroupPolicyErrorBody` — **Case A (typed)**
- **Error arms**: `RawError` [400, 404, 409, 500, anything unmapped]

| Type | Source |
| --- | --- |
| `ActionPutGroupPolicyRequest` | `amazon_iam/models/action_put_group_policy_request.py` |
| `ActionPutGroupPolicyRequestDict` | `amazon_iam/models/action_put_group_policy_request.py` |
| `PutGroupPolicyErrorBody` | `amazon_iam/errors/put_group_policy_error.py` |

