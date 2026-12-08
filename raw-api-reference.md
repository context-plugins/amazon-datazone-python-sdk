# Raw Reference

**Raw** endpoints, reached through `with_raw_response`, return `ApiResult[T, E]` and never raise for an API error. For the parsed endpoints, see [API Reference](api-reference.md).

> Source: [AmazonDatazoneClient](amazon_datazone/client.py)

## AccountPools

> Source: [AccountPools](amazon_datazone/apis/account_pools.py)

<details>
<summary><code>def create_account_pool(domain_identifier: str, *, body: V2DomainsAccountPoolsRequest | V2DomainsAccountPoolsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAccountPoolOutput, CreateAccountPoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an account pool.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account_pools.with_raw_response.create_account_pool("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAccountPoolOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccountPoolErrorBody
```

**Async**

```python
result = await async_client.account_pools.with_raw_response.create_account_pool("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAccountPoolOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAccountPoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where the account pool is created. |
| <code>body</code> | <code>[V2DomainsAccountPoolsRequest](amazon_datazone/models/v2_domains_account_pools_request.py) \| [V2DomainsAccountPoolsRequestDict](amazon_datazone/models/v2_domains_account_pools_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateAccountPoolOutput](amazon_datazone/models/create_account_pool_output.py), [CreateAccountPoolErrorBody](amazon_datazone/errors/create_account_pool_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAccountPoolOutput](amazon_datazone/models/create_account_pool_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAccountPoolErrorBody](amazon_datazone/errors/create_account_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_account_pool(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteAccountPoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an account pool.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account_pools.with_raw_response.delete_account_pool("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccountPoolErrorBody
```

**Async**

```python
result = await async_client.account_pools.with_raw_response.delete_account_pool(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAccountPoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where the account pool is deleted. |
| <code>identifier</code> | <code>str</code> | The ID of the account pool to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteAccountPoolErrorBody](amazon_datazone/errors/delete_account_pool_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAccountPoolErrorBody](amazon_datazone/errors/delete_account_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_account_pool(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAccountPoolOutput, GetAccountPoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the details of the account pool.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account_pools.with_raw_response.get_account_pool("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAccountPoolOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountPoolErrorBody
```

**Async**

```python
result = await async_client.account_pools.with_raw_response.get_account_pool(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAccountPoolOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAccountPoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain in which the account pool lives whose details are to be displayed. |
| <code>identifier</code> | <code>str</code> | The ID of the account pool whose details are to be displayed. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetAccountPoolOutput](amazon_datazone/models/get_account_pool_output.py), [GetAccountPoolErrorBody](amazon_datazone/errors/get_account_pool_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAccountPoolOutput](amazon_datazone/models/get_account_pool_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAccountPoolErrorBody](amazon_datazone/errors/get_account_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_account_pools(domain_identifier: str, *, name: str | None = None, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAccountPoolsOutput, ListAccountPoolsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists existing account pools.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account_pools.with_raw_response.list_account_pools("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAccountPoolsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccountPoolsErrorBody
```

**Async**

```python
result = await async_client.account_pools.with_raw_response.list_account_pools("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAccountPoolsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccountPoolsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where exsting account pools are to be listed. |
| <code>name</code> | <code>str \| None</code> | The name of the account pool to be listed.<br>**Default**: <code>None</code> |
| <code>sort_by</code> | <code>[SortByOrStr](amazon_datazone/models/enums/sort_by.py) \| None</code> | The sort by mechanism in which the existing account pools are to be listed.<br>**Default**: <code>None</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](amazon_datazone/models/enums/sort_order.py) \| None</code> | The sort order in which the existing account pools are to be listed.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of account pools is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of account pools, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListAccountPools to list the next set of account pools.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of account pools to return in a single call to ListAccountPools. When the number of account pools to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListAccountPools to list the next set of account pools.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListAccountPoolsOutput](amazon_datazone/models/list_account_pools_output.py), [ListAccountPoolsErrorBody](amazon_datazone/errors/list_account_pools_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAccountPoolsOutput](amazon_datazone/models/list_account_pools_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAccountPoolsErrorBody](amazon_datazone/errors/list_account_pools_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_account_pool(domain_identifier: str, identifier: str, *, body: V2DomainsAccountPoolsRequestUpdateAccountPool | V2DomainsAccountPoolsRequestUpdateAccountPoolDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateAccountPoolOutput, UpdateAccountPoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the account pool.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.account_pools.with_raw_response.update_account_pool("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAccountPoolOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccountPoolErrorBody
```

**Async**

```python
result = await async_client.account_pools.with_raw_response.update_account_pool(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAccountPoolOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAccountPoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The domain ID where the account pool that is to be updated lives. |
| <code>identifier</code> | <code>str</code> | The ID of the account pool that is to be updated. |
| <code>body</code> | <code>[V2DomainsAccountPoolsRequestUpdateAccountPool](amazon_datazone/models/v2_domains_account_pools_request_update_account_pool.py) \| [V2DomainsAccountPoolsRequestUpdateAccountPoolDict](amazon_datazone/models/v2_domains_account_pools_request_update_account_pool.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateAccountPoolOutput](amazon_datazone/models/update_account_pool_output.py), [UpdateAccountPoolErrorBody](amazon_datazone/errors/update_account_pool_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateAccountPoolOutput](amazon_datazone/models/update_account_pool_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAccountPoolErrorBody](amazon_datazone/errors/update_account_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Actions

> Source: [Actions](amazon_datazone/apis/actions.py)

<details>
<summary><code>def create_environment_action(domain_identifier: str, environment_identifier: str, *, body: V2DomainsEnvironmentsActionsRequest | V2DomainsEnvironmentsActionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateEnvironmentActionOutput, CreateEnvironmentActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an action for the environment, for example, creates a console link for an analytics tool that is available in this environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.actions.with_raw_response.create_environment_action("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateEnvironmentActionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEnvironmentActionErrorBody
```

**Async**

```python
result = await async_client.actions.with_raw_response.create_environment_action(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateEnvironmentActionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEnvironmentActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the environment action is created. |
| <code>environment_identifier</code> | <code>str</code> | The ID of the environment in which the environment action is created. |
| <code>body</code> | <code>[V2DomainsEnvironmentsActionsRequest](amazon_datazone/models/v2_domains_environments_actions_request.py) \| [V2DomainsEnvironmentsActionsRequestDict](amazon_datazone/models/v2_domains_environments_actions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateEnvironmentActionOutput](amazon_datazone/models/create_environment_action_output.py), [CreateEnvironmentActionErrorBody](amazon_datazone/errors/create_environment_action_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateEnvironmentActionOutput](amazon_datazone/models/create_environment_action_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateEnvironmentActionErrorBody](amazon_datazone/errors/create_environment_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_environment_action(domain_identifier: str, environment_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteEnvironmentActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an action for the environment, for example, deletes a console link for an analytics tool that is available in this environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.actions.with_raw_response.delete_environment_action(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEnvironmentActionErrorBody
```

**Async**

```python
result = await async_client.actions.with_raw_response.delete_environment_action(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEnvironmentActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which an environment action is deleted. |
| <code>environment_identifier</code> | <code>str</code> | The ID of the environment where an environment action is deleted. |
| <code>identifier</code> | <code>str</code> | The ID of the environment action that is deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;str, [DeleteEnvironmentActionErrorBody](amazon_datazone/errors/delete_environment_action_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteEnvironmentActionErrorBody](amazon_datazone/errors/delete_environment_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_environment_action(domain_identifier: str, environment_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetEnvironmentActionOutput, GetEnvironmentActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the specified environment action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.actions.with_raw_response.get_environment_action(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEnvironmentActionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnvironmentActionErrorBody
```

**Async**

```python
result = await async_client.actions.with_raw_response.get_environment_action(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEnvironmentActionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnvironmentActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the GetEnvironmentAction API is invoked. |
| <code>environment_identifier</code> | <code>str</code> | The environment ID of the environment action. |
| <code>identifier</code> | <code>str</code> | The ID of the environment action |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetEnvironmentActionOutput](amazon_datazone/models/get_environment_action_output.py), [GetEnvironmentActionErrorBody](amazon_datazone/errors/get_environment_action_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetEnvironmentActionOutput](amazon_datazone/models/get_environment_action_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetEnvironmentActionErrorBody](amazon_datazone/errors/get_environment_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_environment_actions(domain_identifier: str, environment_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListEnvironmentActionsOutput, ListEnvironmentActionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists existing environment actions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.actions.with_raw_response.list_environment_actions("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEnvironmentActionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEnvironmentActionsErrorBody
```

**Async**

```python
result = await async_client.actions.with_raw_response.list_environment_actions(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEnvironmentActionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEnvironmentActionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the environment actions are listed. |
| <code>environment_identifier</code> | <code>str</code> | The ID of the envrironment whose environment actions are listed. |
| <code>next_token</code> | <code>str \| None</code> | When the number of environment actions is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of environment actions, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListEnvironmentActions to list the next set of environment actions.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of environment actions to return in a single call to ListEnvironmentActions. When the number of environment actions to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListEnvironmentActions to list the next set of environment actions.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListEnvironmentActionsOutput](amazon_datazone/models/list_environment_actions_output.py), [ListEnvironmentActionsErrorBody](amazon_datazone/errors/list_environment_actions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListEnvironmentActionsOutput](amazon_datazone/models/list_environment_actions_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListEnvironmentActionsErrorBody](amazon_datazone/errors/list_environment_actions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_environment_action(domain_identifier: str, environment_identifier: str, identifier: str, *, body: V2DomainsEnvironmentsActionsIdentifierRequest | V2DomainsEnvironmentsActionsIdentifierRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateEnvironmentActionOutput, UpdateEnvironmentActionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an environment action.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.actions.with_raw_response.update_environment_action(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateEnvironmentActionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEnvironmentActionErrorBody
```

**Async**

```python
result = await async_client.actions.with_raw_response.update_environment_action(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateEnvironmentActionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEnvironmentActionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The domain ID of the environment action. |
| <code>environment_identifier</code> | <code>str</code> | The environment ID of the environment action. |
| <code>identifier</code> | <code>str</code> | The ID of the environment action. |
| <code>body</code> | <code>[V2DomainsEnvironmentsActionsIdentifierRequest](amazon_datazone/models/v2_domains_environments_actions_identifier_request.py) \| [V2DomainsEnvironmentsActionsIdentifierRequestDict](amazon_datazone/models/v2_domains_environments_actions_identifier_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateEnvironmentActionOutput](amazon_datazone/models/update_environment_action_output.py), [UpdateEnvironmentActionErrorBody](amazon_datazone/errors/update_environment_action_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateEnvironmentActionOutput](amazon_datazone/models/update_environment_action_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateEnvironmentActionErrorBody](amazon_datazone/errors/update_environment_action_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## AssetTypes

> Source: [AssetTypes](amazon_datazone/apis/asset_types.py)

<details>
<summary><code>def create_asset_type(domain_identifier: str, *, body: V2DomainsAssetTypesRequest | V2DomainsAssetTypesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAssetTypeOutput, CreateAssetTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a custom asset type. Prerequisites: The formsInput field is required, however, can be passed as empty (e.g. -forms-input {}). You must have CreateAssetType permissions. The domain-identifier and owning-project-identifier must be valid and active. The name of the asset type must be unique within the domain — duplicate names will cause failure. JSON input must be valid — incorrect formatting causes Invalid JSON errors.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.asset_types.with_raw_response.create_asset_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAssetTypeOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAssetTypeErrorBody
```

**Async**

```python
result = await async_client.asset_types.with_raw_response.create_asset_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAssetTypeOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAssetTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The unique identifier of the Amazon DataZone domain where the custom asset type is being created. |
| <code>body</code> | <code>[V2DomainsAssetTypesRequest](amazon_datazone/models/v2_domains_asset_types_request.py) \| [V2DomainsAssetTypesRequestDict](amazon_datazone/models/v2_domains_asset_types_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateAssetTypeOutput](amazon_datazone/models/create_asset_type_output.py), [CreateAssetTypeErrorBody](amazon_datazone/errors/create_asset_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAssetTypeOutput](amazon_datazone/models/create_asset_type_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAssetTypeErrorBody](amazon_datazone/errors/create_asset_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_asset_type(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteAssetTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an asset type in Amazon DataZone. Prerequisites: The asset type must exist in the domain. You must have DeleteAssetType permission. The asset type must not be in use (e.g., assigned to any asset). If used, deletion will fail. You should retrieve the asset type using get-asset-type to confirm its presence before deletion.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.asset_types.with_raw_response.delete_asset_type("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAssetTypeErrorBody
```

**Async**

```python
result = await async_client.asset_types.with_raw_response.delete_asset_type(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAssetTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the asset type is deleted. |
| <code>identifier</code> | <code>str</code> | The identifier of the asset type that is deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteAssetTypeErrorBody](amazon_datazone/errors/delete_asset_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAssetTypeErrorBody](amazon_datazone/errors/delete_asset_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_asset_type(domain_identifier: str, identifier: str, *, revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAssetTypeOutput, GetAssetTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an Amazon DataZone asset type. Asset types define the categories and characteristics of different kinds of data assets within Amazon DataZone.. They determine what metadata fields are required, what operations are possible, and how the asset integrates with other Amazon Web Services services. Asset types can range from built-in types like Amazon S3 buckets and Amazon Web Services Glue tables to custom types defined for specific organizational needs. Understanding asset types is crucial for properly organizing and managing different kinds of data resources. Prerequisites: The asset type with identifier must exist in the domain. ResourceNotFoundException. You must have the GetAssetType permission. Ensure the domain-identifier value is correct and accessible.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.asset_types.with_raw_response.get_asset_type("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAssetTypeOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAssetTypeErrorBody
```

**Async**

```python
result = await async_client.asset_types.with_raw_response.get_asset_type("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAssetTypeOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAssetTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the asset type exists. |
| <code>identifier</code> | <code>str</code> | The ID of the asset type. |
| <code>revision</code> | <code>str \| None</code> | The revision of the asset type.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetAssetTypeOutput](amazon_datazone/models/get_asset_type_output.py), [GetAssetTypeErrorBody](amazon_datazone/errors/get_asset_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAssetTypeOutput](amazon_datazone/models/get_asset_type_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAssetTypeErrorBody](amazon_datazone/errors/get_asset_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Assets

> Source: [Assets](amazon_datazone/apis/assets.py)

<details>
<summary><code>def create_asset(domain_identifier: str, *, body: V2DomainsAssetsRequest | V2DomainsAssetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAssetOutput, CreateAssetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an asset in Amazon DataZone catalog. Before creating assets, make sure that the following requirements are met: --domain-identifier must refer to an existing domain. --owning-project-identifier must be a valid project within the domain. Asset type must be created beforehand using create-asset-type, or be a supported system-defined type. For more information, see create-asset-type. --type-revision (if used) must match a valid revision of the asset type. formsInput is required when it is associated as required in the asset-type. For more information, see create-form-type. Form content must include all required fields as per the form schema (e.g., bucketArn). You must invoke the following pre-requisite commands before invoking this API: CreateFormType CreateAssetType

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assets.with_raw_response.create_asset("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAssetOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAssetErrorBody
```

**Async**

```python
result = await async_client.assets.with_raw_response.create_asset("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAssetOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAssetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | Amazon DataZone domain where the asset is created. |
| <code>body</code> | <code>[V2DomainsAssetsRequest](amazon_datazone/models/v2_domains_assets_request.py) \| [V2DomainsAssetsRequestDict](amazon_datazone/models/v2_domains_assets_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateAssetOutput](amazon_datazone/models/create_asset_output.py), [CreateAssetErrorBody](amazon_datazone/errors/create_asset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAssetOutput](amazon_datazone/models/create_asset_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAssetErrorBody](amazon_datazone/errors/create_asset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_asset(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteAssetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an asset in Amazon DataZone. --domain-identifier must refer to a valid and existing domain. --identifier must refer to an existing asset in the specified domain. Asset must not be referenced in any existing asset filters. Asset must not be linked to any draft or published data product. User must have delete permissions for the domain and project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assets.with_raw_response.delete_asset("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAssetErrorBody
```

**Async**

```python
result = await async_client.assets.with_raw_response.delete_asset("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAssetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the asset is deleted. |
| <code>identifier</code> | <code>str</code> | The identifier of the asset that is deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteAssetErrorBody](amazon_datazone/errors/delete_asset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAssetErrorBody](amazon_datazone/errors/delete_asset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_asset(domain_identifier: str, identifier: str, *, revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAssetOutput, GetAssetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an Amazon DataZone asset. An asset is the fundamental building block in Amazon DataZone, representing any data resource that needs to be cataloged and managed. It can take many forms, from Amazon S3 buckets and database tables to dashboards and machine learning models. Each asset contains comprehensive metadata about the resource, including its location, schema, ownership, and lineage information. Assets are essential for organizing and managing data resources across an organization, making them discoverable and usable while maintaining proper governance. Before using the Amazon DataZone GetAsset command, ensure the following prerequisites are met: Domain identifier must exist and be valid Asset identifier must exist User must have the required permissions to perform the action

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.assets.with_raw_response.get_asset("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAssetOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAssetErrorBody
```

**Async**

```python
result = await async_client.assets.with_raw_response.get_asset("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAssetOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAssetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain to which the asset belongs. |
| <code>identifier</code> | <code>str</code> | The ID of the Amazon DataZone asset. This parameter supports either the value of assetId or externalIdentifier as input. If you are passing the value of externalIdentifier, you must prefix this value with externalIdentifer%2F. |
| <code>revision</code> | <code>str \| None</code> | The revision of the Amazon DataZone asset.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetAssetOutput](amazon_datazone/models/get_asset_output.py), [GetAssetErrorBody](amazon_datazone/errors/get_asset_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAssetOutput](amazon_datazone/models/get_asset_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAssetErrorBody](amazon_datazone/errors/get_asset_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Connections

> Source: [Connections](amazon_datazone/apis/connections.py)

<details>
<summary><code>def create_connection(domain_identifier: str, *, body: V2DomainsConnectionsRequest | V2DomainsConnectionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateConnectionOutput, CreateConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new connection. In Amazon DataZone, a connection enables you to connect your resources (domains, projects, and environments) to external resources and services.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connections.with_raw_response.create_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConnectionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectionErrorBody
```

**Async**

```python
result = await async_client.connections.with_raw_response.create_connection("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateConnectionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where the connection is created. |
| <code>body</code> | <code>[V2DomainsConnectionsRequest](amazon_datazone/models/v2_domains_connections_request.py) \| [V2DomainsConnectionsRequestDict](amazon_datazone/models/v2_domains_connections_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateConnectionOutput](amazon_datazone/models/create_connection_output.py), [CreateConnectionErrorBody](amazon_datazone/errors/create_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateConnectionOutput](amazon_datazone/models/create_connection_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateConnectionErrorBody](amazon_datazone/errors/create_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_connection(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteConnectionOutput, DeleteConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes and connection. In Amazon DataZone, a connection enables you to connect your resources (domains, projects, and environments) to external resources and services.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connections.with_raw_response.delete_connection("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteConnectionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectionErrorBody
```

**Async**

```python
result = await async_client.connections.with_raw_response.delete_connection(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteConnectionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where the connection is deleted. |
| <code>identifier</code> | <code>str</code> | The ID of the connection that is deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[DeleteConnectionOutput](amazon_datazone/models/delete_connection_output.py), [DeleteConnectionErrorBody](amazon_datazone/errors/delete_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteConnectionOutput](amazon_datazone/models/delete_connection_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteConnectionErrorBody](amazon_datazone/errors/delete_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_connection(domain_identifier: str, identifier: str, *, with_secret: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetConnectionOutput, GetConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a connection. In Amazon DataZone, a connection enables you to connect your resources (domains, projects, and environments) to external resources and services.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connections.with_raw_response.get_connection("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectionErrorBody
```

**Async**

```python
result = await async_client.connections.with_raw_response.get_connection("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetConnectionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where we get the connection. |
| <code>identifier</code> | <code>str</code> | The connection ID. |
| <code>with_secret</code> | <code>bool \| None</code> | Specifies whether a connection has a secret.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetConnectionOutput](amazon_datazone/models/get_connection_output.py), [GetConnectionErrorBody](amazon_datazone/errors/get_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetConnectionOutput](amazon_datazone/models/get_connection_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetConnectionErrorBody](amazon_datazone/errors/get_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_connections(domain_identifier: str, *, max_results: int | None = None, next_token: str | None = None, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, name: str | None = None, environment_identifier: str | None = None, project_identifier: str | None = None, type_: TypeListConnectionsOrStr | None = None, scope: ScopeListConnectionsOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListConnectionsOutput, ListConnectionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists connections. In Amazon DataZone, a connection enables you to connect your resources (domains, projects, and environments) to external resources and services.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connections.with_raw_response.list_connections("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConnectionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectionsErrorBody
```

**Async**

```python
result = await async_client.connections.with_raw_response.list_connections("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListConnectionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListConnectionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to list connections. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of connections to return in a single call to ListConnections. When the number of connections to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListConnections to list the next set of connections.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of connections is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of connections, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListConnections to list the next set of connections.<br>**Default**: <code>None</code> |
| <code>sort_by</code> | <code>[SortByOrStr](amazon_datazone/models/enums/sort_by.py) \| None</code> | Specifies how you want to sort the listed connections.<br>**Default**: <code>None</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](amazon_datazone/models/enums/sort_order.py) \| None</code> | Specifies the sort order for the listed connections.<br>**Default**: <code>None</code> |
| <code>name</code> | <code>str \| None</code> | The name of the connection.<br>**Default**: <code>None</code> |
| <code>environment_identifier</code> | <code>str \| None</code> | The ID of the environment where you want to list connections.<br>**Default**: <code>None</code> |
| <code>project_identifier</code> | <code>str \| None</code> | The ID of the project where you want to list connections.<br>**Default**: <code>None</code> |
| <code>type_</code> | <code>[TypeListConnectionsOrStr](amazon_datazone/models/enums/type_list_connections.py) \| None</code> | The type of connection.<br>**Default**: <code>None</code> |
| <code>scope</code> | <code>[ScopeListConnectionsOrStr](amazon_datazone/models/enums/scope_list_connections.py) \| None</code> | The scope of the connection.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListConnectionsOutput](amazon_datazone/models/list_connections_output.py), [ListConnectionsErrorBody](amazon_datazone/errors/list_connections_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListConnectionsOutput](amazon_datazone/models/list_connections_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListConnectionsErrorBody](amazon_datazone/errors/list_connections_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_connection(domain_identifier: str, identifier: str, *, body: V2DomainsConnectionsRequestUpdateConnection | V2DomainsConnectionsRequestUpdateConnectionDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateConnectionOutput, UpdateConnectionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a connection. In Amazon DataZone, a connection enables you to connect your resources (domains, projects, and environments) to external resources and services.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.connections.with_raw_response.update_connection("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConnectionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectionErrorBody
```

**Async**

```python
result = await async_client.connections.with_raw_response.update_connection(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateConnectionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateConnectionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where a connection is to be updated. |
| <code>identifier</code> | <code>str</code> | The ID of the connection to be updated. |
| <code>body</code> | <code>[V2DomainsConnectionsRequestUpdateConnection](amazon_datazone/models/v2_domains_connections_request_update_connection.py) \| [V2DomainsConnectionsRequestUpdateConnectionDict](amazon_datazone/models/v2_domains_connections_request_update_connection.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateConnectionOutput](amazon_datazone/models/update_connection_output.py), [UpdateConnectionErrorBody](amazon_datazone/errors/update_connection_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateConnectionOutput](amazon_datazone/models/update_connection_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateConnectionErrorBody](amazon_datazone/errors/update_connection_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DataExportConfiguration

> Source: [DataExportConfiguration](amazon_datazone/apis/data_export_configuration.py)

<details>
<summary><code>def delete_data_export_configuration(domain_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteDataExportConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes data export configuration for a domain. This operation does not delete the S3 table created by the PutDataExportConfiguration operation. To temporarily disable export without deleting the configuration, use the PutDataExportConfiguration operation with the --no-enable-export flag instead. This allows you to re-enable export for the same domain using the --enable-export flag without deleting S3 table.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_export_configuration.with_raw_response.delete_data_export_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataExportConfigurationErrorBody
```

**Async**

```python
result = await async_client.data_export_configuration.with_raw_response.delete_data_export_configuration(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataExportConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The domain ID for which you want to delete the data export configuration. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteDataExportConfigurationErrorBody](amazon_datazone/errors/delete_data_export_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDataExportConfigurationErrorBody](amazon_datazone/errors/delete_data_export_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_data_export_configuration(domain_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDataExportConfigurationOutput, GetDataExportConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets data export configuration details.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_export_configuration.with_raw_response.get_data_export_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataExportConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataExportConfigurationErrorBody
```

**Async**

```python
result = await async_client.data_export_configuration.with_raw_response.get_data_export_configuration(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataExportConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataExportConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to get the data export configuration details. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetDataExportConfigurationOutput](amazon_datazone/models/get_data_export_configuration_output.py), [GetDataExportConfigurationErrorBody](amazon_datazone/errors/get_data_export_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDataExportConfigurationOutput](amazon_datazone/models/get_data_export_configuration_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDataExportConfigurationErrorBody](amazon_datazone/errors/get_data_export_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_data_export_configuration(domain_identifier: str, *, body: V2DomainsDataExportConfigurationRequest | V2DomainsDataExportConfigurationRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], PutDataExportConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates data export configuration details. If you want to temporarily disable export and later re-enable it for the same domain, use the --no-enable-export flag to disable and the --enable-export flag to re-enable. This preserves the configuration and allows you to re-enable export without deleting S3 table. You can enable asset metadata export for only one domain per account per Region. To enable export for a different domain, complete the following steps: Delete the export configuration for the currently enabled domain using the DeleteDataExportConfiguration operation. Delete the asset S3 table under the aws-sagemaker-catalog S3 table bucket. We recommend backing up the S3 table before deletion. Call the PutDataExportConfiguration API to enable export for the new domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_export_configuration.with_raw_response.put_data_export_configuration("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDataExportConfigurationErrorBody
```

**Async**

```python
result = await async_client.data_export_configuration.with_raw_response.put_data_export_configuration(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutDataExportConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The domain ID for which you want to create data export configuration details. |
| <code>body</code> | <code>[V2DomainsDataExportConfigurationRequest](amazon_datazone/models/v2_domains_data_export_configuration_request.py) \| [V2DomainsDataExportConfigurationRequestDict](amazon_datazone/models/v2_domains_data_export_configuration_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [PutDataExportConfigurationErrorBody](amazon_datazone/errors/put_data_export_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[PutDataExportConfigurationErrorBody](amazon_datazone/errors/put_data_export_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DataProducts

> Source: [DataProducts](amazon_datazone/apis/data_products.py)

<details>
<summary><code>def create_data_product(domain_identifier: str, *, body: V2DomainsDataProductsRequest | V2DomainsDataProductsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDataProductOutput, CreateDataProductErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a data product. A data product is a comprehensive package that combines data assets with their associated metadata, documentation, and access controls. It's designed to serve specific business needs or use cases, making it easier for users to find and consume data appropriately. Data products include important information about data quality, freshness, and usage guidelines, effectively bridging the gap between data producers and consumers while ensuring proper governance. Prerequisites: The domain must exist and be accessible. The owning project must be valid and active. The name must be unique within the domain (no existing data product with the same name). User must have create permissions for data products in the project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_products.with_raw_response.create_data_product("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDataProductOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataProductErrorBody
```

**Async**

```python
result = await async_client.data_products.with_raw_response.create_data_product("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDataProductOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataProductErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where the data product is created. |
| <code>body</code> | <code>[V2DomainsDataProductsRequest](amazon_datazone/models/v2_domains_data_products_request.py) \| [V2DomainsDataProductsRequestDict](amazon_datazone/models/v2_domains_data_products_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateDataProductOutput](amazon_datazone/models/create_data_product_output.py), [CreateDataProductErrorBody](amazon_datazone/errors/create_data_product_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDataProductOutput](amazon_datazone/models/create_data_product_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDataProductErrorBody](amazon_datazone/errors/create_data_product_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_data_product(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteDataProductErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a data product in Amazon DataZone. Prerequisites: The data product must exist and not be deleted or archived. The user must have delete permissions for the data product. Domain and project must be active.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_products.with_raw_response.delete_data_product("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataProductErrorBody
```

**Async**

```python
result = await async_client.data_products.with_raw_response.delete_data_product(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataProductErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the data product is deleted. |
| <code>identifier</code> | <code>str</code> | The identifier of the data product that is deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteDataProductErrorBody](amazon_datazone/errors/delete_data_product_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDataProductErrorBody](amazon_datazone/errors/delete_data_product_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_data_product(domain_identifier: str, identifier: str, *, revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDataProductOutput, GetDataProductErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the data product. Prerequisites: The data product ID must exist. The domain must be valid and accessible. User must have read or discovery permissions for the data product.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_products.with_raw_response.get_data_product("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataProductOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataProductErrorBody
```

**Async**

```python
result = await async_client.data_products.with_raw_response.get_data_product(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataProductOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataProductErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where the data product lives. |
| <code>identifier</code> | <code>str</code> | The ID of the data product. |
| <code>revision</code> | <code>str \| None</code> | The revision of the data product.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetDataProductOutput](amazon_datazone/models/get_data_product_output.py), [GetDataProductErrorBody](amazon_datazone/errors/get_data_product_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDataProductOutput](amazon_datazone/models/get_data_product_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDataProductErrorBody](amazon_datazone/errors/get_data_product_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DataSources

> Source: [DataSources](amazon_datazone/apis/data_sources.py)

<details>
<summary><code>def create_data_source(domain_identifier: str, *, body: V2DomainsDataSourcesRequest | V2DomainsDataSourcesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDataSourceOutput, CreateDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon DataZone data source.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_sources.with_raw_response.create_data_source("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDataSourceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataSourceErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.create_data_source("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDataSourceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain where the data source is created. |
| <code>body</code> | <code>[V2DomainsDataSourcesRequest](amazon_datazone/models/v2_domains_data_sources_request.py) \| [V2DomainsDataSourcesRequestDict](amazon_datazone/models/v2_domains_data_sources_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateDataSourceOutput](amazon_datazone/models/create_data_source_output.py), [CreateDataSourceErrorBody](amazon_datazone/errors/create_data_source_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDataSourceOutput](amazon_datazone/models/create_data_source_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDataSourceErrorBody](amazon_datazone/errors/create_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_data_source(domain_identifier: str, identifier: str, *, client_token: str | None = None, retain_permissions_on_revoke_failure: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDataSourceOutput, DeleteDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a data source in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_sources.with_raw_response.delete_data_source("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDataSourceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataSourceErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.delete_data_source(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDataSourceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the data source is deleted. |
| <code>identifier</code> | <code>str</code> | The identifier of the data source that is deleted. |
| <code>client_token</code> | <code>str \| None</code> | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.<br>**Default**: <code>None</code> |
| <code>retain_permissions_on_revoke_failure</code> | <code>bool \| None</code> | Specifies that the granted permissions are retained in case of a self-subscribe functionality failure for a data source.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[DeleteDataSourceOutput](amazon_datazone/models/delete_data_source_output.py), [DeleteDataSourceErrorBody](amazon_datazone/errors/delete_data_source_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDataSourceOutput](amazon_datazone/models/delete_data_source_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDataSourceErrorBody](amazon_datazone/errors/delete_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_data_source(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDataSourceOutput, GetDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an Amazon DataZone data source.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_sources.with_raw_response.get_data_source("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataSourceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataSourceErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.get_data_source("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataSourceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the data source exists. |
| <code>identifier</code> | <code>str</code> | The ID of the Amazon DataZone data source. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetDataSourceOutput](amazon_datazone/models/get_data_source_output.py), [GetDataSourceErrorBody](amazon_datazone/errors/get_data_source_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDataSourceOutput](amazon_datazone/models/get_data_source_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDataSourceErrorBody](amazon_datazone/errors/get_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_data_sources(domain_identifier: str, project_identifier: str, *, environment_identifier: str | None = None, connection_identifier: str | None = None, type_: str | None = None, status: StatusListDataSourcesOrStr | None = None, name: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDataSourcesOutput, ListDataSourcesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists data sources in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_sources.with_raw_response.list_data_sources("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSourcesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSourcesErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.list_data_sources(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSourcesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSourcesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which to list the data sources. |
| <code>project_identifier</code> | <code>str</code> | The identifier of the project in which to list data sources. |
| <code>environment_identifier</code> | <code>str \| None</code> | The identifier of the environment in which to list the data sources.<br>**Default**: <code>None</code> |
| <code>connection_identifier</code> | <code>str \| None</code> | The ID of the connection.<br>**Default**: <code>None</code> |
| <code>type_</code> | <code>str \| None</code> | The type of the data source.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusListDataSourcesOrStr](amazon_datazone/models/enums/status_list_data_sources.py) \| None</code> | The status of the data source.<br>**Default**: <code>None</code> |
| <code>name</code> | <code>str \| None</code> | The name of the data source.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of data sources is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of data sources, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListDataSources to list the next set of data sources.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of data sources to return in a single call to ListDataSources. When the number of data sources to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListDataSources to list the next set of data sources.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListDataSourcesOutput](amazon_datazone/models/list_data_sources_output.py), [ListDataSourcesErrorBody](amazon_datazone/errors/list_data_sources_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDataSourcesOutput](amazon_datazone/models/list_data_sources_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDataSourcesErrorBody](amazon_datazone/errors/list_data_sources_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_data_source(domain_identifier: str, identifier: str, *, body: V2DomainsDataSourcesRequestUpdateDataSource | V2DomainsDataSourcesRequestUpdateDataSourceDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDataSourceOutput, UpdateDataSourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified data source in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.data_sources.with_raw_response.update_data_source("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDataSourceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDataSourceErrorBody
```

**Async**

```python
result = await async_client.data_sources.with_raw_response.update_data_source(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDataSourceOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDataSourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the domain in which to update a data source. |
| <code>identifier</code> | <code>str</code> | The identifier of the data source to be updated. |
| <code>body</code> | <code>[V2DomainsDataSourcesRequestUpdateDataSource](amazon_datazone/models/v2_domains_data_sources_request_update_data_source.py) \| [V2DomainsDataSourcesRequestUpdateDataSourceDict](amazon_datazone/models/v2_domains_data_sources_request_update_data_source.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateDataSourceOutput](amazon_datazone/models/update_data_source_output.py), [UpdateDataSourceErrorBody](amazon_datazone/errors/update_data_source_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDataSourceOutput](amazon_datazone/models/update_data_source_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDataSourceErrorBody](amazon_datazone/errors/update_data_source_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Designations

> Source: [Designations](amazon_datazone/apis/designations.py)

<details>
<summary><code>def create_designation(domain_identifier: str, *, body: V2DomainsDesignationsRequest | V2DomainsDesignationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDesignationOutput, CreateDesignationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a new user-defined designation with a Cedar permit policy. The designation defines a named role that can be assigned to project members through CreateProjectMembership or granted through AddPolicyGrant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.designations.with_raw_response.create_designation("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDesignationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDesignationErrorBody
```

**Async**

```python
result = await async_client.designations.with_raw_response.create_designation("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDesignationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDesignationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which the designation is created. |
| <code>body</code> | <code>[V2DomainsDesignationsRequest](amazon_datazone/models/v2_domains_designations_request.py) \| [V2DomainsDesignationsRequestDict](amazon_datazone/models/v2_domains_designations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateDesignationOutput](amazon_datazone/models/create_designation_output.py), [CreateDesignationErrorBody](amazon_datazone/errors/create_designation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDesignationOutput](amazon_datazone/models/create_designation_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDesignationErrorBody](amazon_datazone/errors/create_designation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_designation(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteDesignationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a user-created designation. Managed designations cannot be deleted. The call fails if the designation has deletionProtection enabled or if any project member still holds it. This operation is idempotent.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.designations.with_raw_response.delete_designation("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDesignationErrorBody
```

**Async**

```python
result = await async_client.designations.with_raw_response.delete_designation(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDesignationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain that contains the designation to delete. |
| <code>identifier</code> | <code>str</code> | The unique ID of the designation to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteDesignationErrorBody](amazon_datazone/errors/delete_designation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDesignationErrorBody](amazon_datazone/errors/delete_designation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_designation(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDesignationOutput, GetDesignationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the details of a designation, including its Cedar permit policy. Returns the full designation record for both system-managed and user-created designations.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.designations.with_raw_response.get_designation("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDesignationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDesignationErrorBody
```

**Async**

```python
result = await async_client.designations.with_raw_response.get_designation("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDesignationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDesignationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain that contains the designation. |
| <code>identifier</code> | <code>str</code> | The unique ID of the designation to retrieve. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetDesignationOutput](amazon_datazone/models/get_designation_output.py), [GetDesignationErrorBody](amazon_datazone/errors/get_designation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDesignationOutput](amazon_datazone/models/get_designation_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDesignationErrorBody](amazon_datazone/errors/get_designation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_designations(domain_identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDesignationsOutput, ListDesignationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the designations in a domain. The response returns system-managed designations first, followed by user-created designations in alphabetical order by name. Results are paginated. Use nextToken to retrieve additional pages of results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.designations.with_raw_response.list_designations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDesignationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDesignationsErrorBody
```

**Async**

```python
result = await async_client.designations.with_raw_response.list_designations("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDesignationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDesignationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain that contains the designations to list. |
| <code>next_token</code> | <code>str \| None</code> | If the results exceed the value of MaxResults, the previous call returns a pagination token. Specify this token in a subsequent call to ListDesignations to retrieve the next set of results. If not specified, the operation returns the first page of results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of designations to return in a single call to ListDesignations. If the number of designations exceeds MaxResults, the response includes a NextToken value. Use that token in a subsequent call to ListDesignations to retrieve the next set of designations. The default value is 20.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListDesignationsOutput](amazon_datazone/models/list_designations_output.py), [ListDesignationsErrorBody](amazon_datazone/errors/list_designations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDesignationsOutput](amazon_datazone/models/list_designations_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDesignationsErrorBody](amazon_datazone/errors/list_designations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_designation(domain_identifier: str, identifier: str, *, body: V2DomainsDesignationsRequestUpdateDesignation | V2DomainsDesignationsRequestUpdateDesignationDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDesignationOutput, UpdateDesignationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an existing user-created designation. Managed designations cannot be modified. Omit a field to leave its current value unchanged.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.designations.with_raw_response.update_designation("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDesignationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDesignationErrorBody
```

**Async**

```python
result = await async_client.designations.with_raw_response.update_designation(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDesignationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDesignationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain that contains the designation to update. |
| <code>identifier</code> | <code>str</code> | The unique ID of the designation to update. |
| <code>body</code> | <code>[V2DomainsDesignationsRequestUpdateDesignation](amazon_datazone/models/v2_domains_designations_request_update_designation.py) \| [V2DomainsDesignationsRequestUpdateDesignationDict](amazon_datazone/models/v2_domains_designations_request_update_designation.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateDesignationOutput](amazon_datazone/models/update_designation_output.py), [UpdateDesignationErrorBody](amazon_datazone/errors/update_designation_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDesignationOutput](amazon_datazone/models/update_designation_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDesignationErrorBody](amazon_datazone/errors/update_designation_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## DomainUnits

> Source: [DomainUnits](amazon_datazone/apis/domain_units.py)

<details>
<summary><code>def create_domain_unit(domain_identifier: str, *, body: V2DomainsDomainUnitsRequest | V2DomainsDomainUnitsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDomainUnitOutput, CreateDomainUnitErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a domain unit in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_units.with_raw_response.create_domain_unit("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainUnitOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainUnitErrorBody
```

**Async**

```python
result = await async_client.domain_units.with_raw_response.create_domain_unit("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainUnitOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainUnitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to crate a domain unit. |
| <code>body</code> | <code>[V2DomainsDomainUnitsRequest](amazon_datazone/models/v2_domains_domain_units_request.py) \| [V2DomainsDomainUnitsRequestDict](amazon_datazone/models/v2_domains_domain_units_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateDomainUnitOutput](amazon_datazone/models/create_domain_unit_output.py), [CreateDomainUnitErrorBody](amazon_datazone/errors/create_domain_unit_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDomainUnitOutput](amazon_datazone/models/create_domain_unit_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDomainUnitErrorBody](amazon_datazone/errors/create_domain_unit_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_domain_unit(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteDomainUnitErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a domain unit.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_units.with_raw_response.delete_domain_unit("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainUnitErrorBody
```

**Async**

```python
result = await async_client.domain_units.with_raw_response.delete_domain_unit(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainUnitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to delete a domain unit. |
| <code>identifier</code> | <code>str</code> | The ID of the domain unit that you want to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteDomainUnitErrorBody](amazon_datazone/errors/delete_domain_unit_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDomainUnitErrorBody](amazon_datazone/errors/delete_domain_unit_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_domain_unit(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDomainUnitOutput, GetDomainUnitErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the details of the specified domain unit.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_units.with_raw_response.get_domain_unit("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDomainUnitOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainUnitErrorBody
```

**Async**

```python
result = await async_client.domain_units.with_raw_response.get_domain_unit("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDomainUnitOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainUnitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to get a domain unit. |
| <code>identifier</code> | <code>str</code> | The identifier of the domain unit that you want to get. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetDomainUnitOutput](amazon_datazone/models/get_domain_unit_output.py), [GetDomainUnitErrorBody](amazon_datazone/errors/get_domain_unit_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDomainUnitOutput](amazon_datazone/models/get_domain_unit_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDomainUnitErrorBody](amazon_datazone/errors/get_domain_unit_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_domain_units_for_parent(domain_identifier: str, parent_domain_unit_identifier: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDomainUnitsForParentOutput, ListDomainUnitsForParentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists child domain units for the specified parent domain unit.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_units.with_raw_response.list_domain_units_for_parent(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainUnitsForParentOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainUnitsForParentErrorBody
```

**Async**

```python
result = await async_client.domain_units.with_raw_response.list_domain_units_for_parent(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainUnitsForParentOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainUnitsForParentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain in which you want to list domain units for a parent domain unit. |
| <code>parent_domain_unit_identifier</code> | <code>str</code> | The ID of the parent domain unit. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of domain units to return in a single call to ListDomainUnitsForParent. When the number of domain units to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListDomainUnitsForParent to list the next set of domain units.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of domain units is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of domain units, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListDomainUnitsForParent to list the next set of domain units.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListDomainUnitsForParentOutput](amazon_datazone/models/list_domain_units_for_parent_output.py), [ListDomainUnitsForParentErrorBody](amazon_datazone/errors/list_domain_units_for_parent_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDomainUnitsForParentOutput](amazon_datazone/models/list_domain_units_for_parent_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDomainUnitsForParentErrorBody](amazon_datazone/errors/list_domain_units_for_parent_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_domain_unit(domain_identifier: str, identifier: str, *, body: V2DomainsDomainUnitsRequestUpdateDomainUnit | V2DomainsDomainUnitsRequestUpdateDomainUnitDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDomainUnitOutput, UpdateDomainUnitErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the domain unit.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domain_units.with_raw_response.update_domain_unit("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDomainUnitOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainUnitErrorBody
```

**Async**

```python
result = await async_client.domain_units.with_raw_response.update_domain_unit(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDomainUnitOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainUnitErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to update a domain unit. |
| <code>identifier</code> | <code>str</code> | The ID of the domain unit that you want to update. |
| <code>body</code> | <code>[V2DomainsDomainUnitsRequestUpdateDomainUnit](amazon_datazone/models/v2_domains_domain_units_request_update_domain_unit.py) \| [V2DomainsDomainUnitsRequestUpdateDomainUnitDict](amazon_datazone/models/v2_domains_domain_units_request_update_domain_unit.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateDomainUnitOutput](amazon_datazone/models/update_domain_unit_output.py), [UpdateDomainUnitErrorBody](amazon_datazone/errors/update_domain_unit_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDomainUnitOutput](amazon_datazone/models/update_domain_unit_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDomainUnitErrorBody](amazon_datazone/errors/update_domain_unit_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Domains

> Source: [Domains](amazon_datazone/apis/domains.py)

<details>
<summary><code>def create_domain(*, body: V2DomainsRequest | V2DomainsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDomainOutput, CreateDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon DataZone domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.create_domain()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.create_domain()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDomainOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>body</code> | <code>[V2DomainsRequest](amazon_datazone/models/v2_domains_request.py) \| [V2DomainsRequestDict](amazon_datazone/models/v2_domains_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateDomainOutput](amazon_datazone/models/create_domain_output.py), [CreateDomainErrorBody](amazon_datazone/errors/create_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDomainOutput](amazon_datazone/models/create_domain_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDomainErrorBody](amazon_datazone/errors/create_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_domain(identifier: str, *, client_token: str | None = None, skip_deletion_check: bool | None = None, cascade_delete: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteDomainOutput, DeleteDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a Amazon DataZone domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.delete_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDomainOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.delete_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteDomainOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | The identifier of the Amazon Web Services domain that is to be deleted. |
| <code>client_token</code> | <code>str \| None</code> | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.<br>**Default**: <code>None</code> |
| <code>skip_deletion_check</code> | <code>bool \| None</code> | Specifies whether to skip the check that prevents deletion of a domain that still contains resources. When you use this parameter, Amazon DataZone deletes the domain but might not remove its associated resources, which can leave orphaned resources behind. To delete a domain and fully clean up its associated resources, use cascadeDelete instead. You can't use this parameter together with cascadeDelete.<br>**Default**: <code>None</code> |
| <code>cascade_delete</code> | <code>bool \| None</code> | Specifies whether to delete the domain along with all of its associated resources. When you use this parameter, Amazon DataZone deletes the domain and cleanly removes its associated resources without leaving orphaned resources behind. Amazon DataZone reports deletion progress in the deleteProgress field. Amazon DataZone reports any resources that it can't delete in the failureReasons field of the GetDomain response. You can't use this parameter together with skipDeletionCheck. If you don't specify a value, the default is false.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[DeleteDomainOutput](amazon_datazone/models/delete_domain_output.py), [DeleteDomainErrorBody](amazon_datazone/errors/delete_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteDomainOutput](amazon_datazone/models/delete_domain_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteDomainErrorBody](amazon_datazone/errors/delete_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_domain(identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDomainOutput, GetDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an Amazon DataZone domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.get_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDomainOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.get_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDomainOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | The identifier of the specified Amazon DataZone domain. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetDomainOutput](amazon_datazone/models/get_domain_output.py), [GetDomainErrorBody](amazon_datazone/errors/get_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDomainOutput](amazon_datazone/models/get_domain_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDomainErrorBody](amazon_datazone/errors/get_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_domains(*, status: StatusListDomainsOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDomainsOutput, ListDomainsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists Amazon DataZone domains.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.list_domains()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainsErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.list_domains()
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDomainsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDomainsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>status</code> | <code>[StatusListDomainsOrStr](amazon_datazone/models/enums/status_list_domains.py) \| None</code> | The status of the data source.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of domains to return in a single call to ListDomains. When the number of domains to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListDomains to list the next set of domains.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of domains is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of domains, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListDomains to list the next set of domains.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListDomainsOutput](amazon_datazone/models/list_domains_output.py), [ListDomainsErrorBody](amazon_datazone/errors/list_domains_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDomainsOutput](amazon_datazone/models/list_domains_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDomainsErrorBody](amazon_datazone/errors/list_domains_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_domain(identifier: str, *, client_token: str | None = None, body: V2DomainsRequestUpdateDomain | V2DomainsRequestUpdateDomainDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateDomainOutput, UpdateDomainErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a Amazon DataZone domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.domains.with_raw_response.update_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDomainOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainErrorBody
```

**Async**

```python
result = await async_client.domains.with_raw_response.update_domain("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateDomainOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateDomainErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>identifier</code> | <code>str</code> | The ID of the Amazon Web Services domain that is to be updated. |
| <code>client_token</code> | <code>str \| None</code> | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2DomainsRequestUpdateDomain](amazon_datazone/models/v2_domains_request_update_domain.py) \| [V2DomainsRequestUpdateDomainDict](amazon_datazone/models/v2_domains_request_update_domain.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateDomainOutput](amazon_datazone/models/update_domain_output.py), [UpdateDomainErrorBody](amazon_datazone/errors/update_domain_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateDomainOutput](amazon_datazone/models/update_domain_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateDomainErrorBody](amazon_datazone/errors/update_domain_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EnvironmentBlueprintConfigurations

> Source: [EnvironmentBlueprintConfigurations](amazon_datazone/apis/environment_blueprint_configurations.py)

<details>
<summary><code>def delete_environment_blueprint_configuration(domain_identifier: str, environment_blueprint_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteEnvironmentBlueprintConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the blueprint configuration in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environment_blueprint_configurations.with_raw_response.delete_environment_blueprint_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEnvironmentBlueprintConfigurationErrorBody
```

**Async**

```python
result = await async_client.environment_blueprint_configurations.with_raw_response.delete_environment_blueprint_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEnvironmentBlueprintConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the blueprint configuration is deleted. |
| <code>environment_blueprint_identifier</code> | <code>str</code> | The ID of the blueprint the configuration of which is deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteEnvironmentBlueprintConfigurationErrorBody](amazon_datazone/errors/delete_environment_blueprint_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteEnvironmentBlueprintConfigurationErrorBody](amazon_datazone/errors/delete_environment_blueprint_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_environment_blueprint_configuration(domain_identifier: str, environment_blueprint_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetEnvironmentBlueprintConfigurationOutput, GetEnvironmentBlueprintConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the blueprint configuration in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environment_blueprint_configurations.with_raw_response.get_environment_blueprint_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEnvironmentBlueprintConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnvironmentBlueprintConfigurationErrorBody
```

**Async**

```python
result = await async_client.environment_blueprint_configurations.with_raw_response.get_environment_blueprint_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEnvironmentBlueprintConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnvironmentBlueprintConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain where this blueprint exists. |
| <code>environment_blueprint_identifier</code> | <code>str</code> | He ID of the blueprint. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetEnvironmentBlueprintConfigurationOutput](amazon_datazone/models/get_environment_blueprint_configuration_output.py), [GetEnvironmentBlueprintConfigurationErrorBody](amazon_datazone/errors/get_environment_blueprint_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetEnvironmentBlueprintConfigurationOutput](amazon_datazone/models/get_environment_blueprint_configuration_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetEnvironmentBlueprintConfigurationErrorBody](amazon_datazone/errors/get_environment_blueprint_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_environment_blueprint_configurations(domain_identifier: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListEnvironmentBlueprintConfigurationsOutput, ListEnvironmentBlueprintConfigurationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists blueprint configurations for a Amazon DataZone environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environment_blueprint_configurations.with_raw_response.list_environment_blueprint_configurations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEnvironmentBlueprintConfigurationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEnvironmentBlueprintConfigurationsErrorBody
```

**Async**

```python
result = await async_client.environment_blueprint_configurations.with_raw_response.list_environment_blueprint_configurations(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEnvironmentBlueprintConfigurationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEnvironmentBlueprintConfigurationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of blueprint configurations to return in a single call to ListEnvironmentBlueprintConfigurations. When the number of configurations to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListEnvironmentBlueprintConfigurations to list the next set of configurations.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of blueprint configurations is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of configurations, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListEnvironmentBlueprintConfigurations to list the next set of configurations.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListEnvironmentBlueprintConfigurationsOutput](amazon_datazone/models/list_environment_blueprint_configurations_output.py), [ListEnvironmentBlueprintConfigurationsErrorBody](amazon_datazone/errors/list_environment_blueprint_configurations_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListEnvironmentBlueprintConfigurationsOutput](amazon_datazone/models/list_environment_blueprint_configurations_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListEnvironmentBlueprintConfigurationsErrorBody](amazon_datazone/errors/list_environment_blueprint_configurations_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def put_environment_blueprint_configuration(domain_identifier: str, environment_blueprint_identifier: str, *, body: V2DomainsEnvironmentBlueprintConfigurationsRequest | V2DomainsEnvironmentBlueprintConfigurationsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PutEnvironmentBlueprintConfigurationOutput, PutEnvironmentBlueprintConfigurationErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Writes the configuration for the specified environment blueprint in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environment_blueprint_configurations.with_raw_response.put_environment_blueprint_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutEnvironmentBlueprintConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutEnvironmentBlueprintConfigurationErrorBody
```

**Async**

```python
result = await async_client.environment_blueprint_configurations.with_raw_response.put_environment_blueprint_configuration(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PutEnvironmentBlueprintConfigurationOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PutEnvironmentBlueprintConfigurationErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain. |
| <code>environment_blueprint_identifier</code> | <code>str</code> | The identifier of the environment blueprint. |
| <code>body</code> | <code>[V2DomainsEnvironmentBlueprintConfigurationsRequest](amazon_datazone/models/v2_domains_environment_blueprint_configurations_request.py) \| [V2DomainsEnvironmentBlueprintConfigurationsRequestDict](amazon_datazone/models/v2_domains_environment_blueprint_configurations_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[PutEnvironmentBlueprintConfigurationOutput](amazon_datazone/models/put_environment_blueprint_configuration_output.py), [PutEnvironmentBlueprintConfigurationErrorBody](amazon_datazone/errors/put_environment_blueprint_configuration_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PutEnvironmentBlueprintConfigurationOutput](amazon_datazone/models/put_environment_blueprint_configuration_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[PutEnvironmentBlueprintConfigurationErrorBody](amazon_datazone/errors/put_environment_blueprint_configuration_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EnvironmentBlueprints

> Source: [EnvironmentBlueprints](amazon_datazone/apis/environment_blueprints.py)

<details>
<summary><code>def create_environment_blueprint(domain_identifier: str, *, body: V2DomainsEnvironmentBlueprintsRequest | V2DomainsEnvironmentBlueprintsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateEnvironmentBlueprintOutput, CreateEnvironmentBlueprintErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a Amazon DataZone blueprint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environment_blueprints.with_raw_response.create_environment_blueprint("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateEnvironmentBlueprintOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEnvironmentBlueprintErrorBody
```

**Async**

```python
result = await async_client.environment_blueprints.with_raw_response.create_environment_blueprint("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateEnvironmentBlueprintOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEnvironmentBlueprintErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the domain in which this blueprint is created. |
| <code>body</code> | <code>[V2DomainsEnvironmentBlueprintsRequest](amazon_datazone/models/v2_domains_environment_blueprints_request.py) \| [V2DomainsEnvironmentBlueprintsRequestDict](amazon_datazone/models/v2_domains_environment_blueprints_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateEnvironmentBlueprintOutput](amazon_datazone/models/create_environment_blueprint_output.py), [CreateEnvironmentBlueprintErrorBody](amazon_datazone/errors/create_environment_blueprint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateEnvironmentBlueprintOutput](amazon_datazone/models/create_environment_blueprint_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateEnvironmentBlueprintErrorBody](amazon_datazone/errors/create_environment_blueprint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_environment_blueprint(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteEnvironmentBlueprintErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a blueprint in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environment_blueprints.with_raw_response.delete_environment_blueprint(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEnvironmentBlueprintErrorBody
```

**Async**

```python
result = await async_client.environment_blueprints.with_raw_response.delete_environment_blueprint(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEnvironmentBlueprintErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the blueprint is deleted. |
| <code>identifier</code> | <code>str</code> | The ID of the blueprint that is deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;str, [DeleteEnvironmentBlueprintErrorBody](amazon_datazone/errors/delete_environment_blueprint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteEnvironmentBlueprintErrorBody](amazon_datazone/errors/delete_environment_blueprint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_environment_blueprint(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetEnvironmentBlueprintOutput, GetEnvironmentBlueprintErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an Amazon DataZone blueprint.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environment_blueprints.with_raw_response.get_environment_blueprint(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEnvironmentBlueprintOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnvironmentBlueprintErrorBody
```

**Async**

```python
result = await async_client.environment_blueprints.with_raw_response.get_environment_blueprint(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEnvironmentBlueprintOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnvironmentBlueprintErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the domain in which this blueprint exists. |
| <code>identifier</code> | <code>str</code> | The ID of this Amazon DataZone blueprint. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetEnvironmentBlueprintOutput](amazon_datazone/models/get_environment_blueprint_output.py), [GetEnvironmentBlueprintErrorBody](amazon_datazone/errors/get_environment_blueprint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetEnvironmentBlueprintOutput](amazon_datazone/models/get_environment_blueprint_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetEnvironmentBlueprintErrorBody](amazon_datazone/errors/get_environment_blueprint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_environment_blueprints(domain_identifier: str, *, max_results: int | None = None, next_token: str | None = None, name: str | None = None, managed: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListEnvironmentBlueprintsOutput, ListEnvironmentBlueprintsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists blueprints in an Amazon DataZone environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environment_blueprints.with_raw_response.list_environment_blueprints("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEnvironmentBlueprintsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEnvironmentBlueprintsErrorBody
```

**Async**

```python
result = await async_client.environment_blueprints.with_raw_response.list_environment_blueprints("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEnvironmentBlueprintsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEnvironmentBlueprintsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of blueprints to return in a single call to ListEnvironmentBlueprints. When the number of blueprints to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListEnvironmentBlueprints to list the next set of blueprints.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of blueprints in the environment is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of blueprints in the environment, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListEnvironmentBlueprintsto list the next set of blueprints.<br>**Default**: <code>None</code> |
| <code>name</code> | <code>str \| None</code> | The name of the Amazon DataZone environment.<br>**Default**: <code>None</code> |
| <code>managed</code> | <code>bool \| None</code> | Specifies whether the environment blueprint is managed by Amazon DataZone.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListEnvironmentBlueprintsOutput](amazon_datazone/models/list_environment_blueprints_output.py), [ListEnvironmentBlueprintsErrorBody](amazon_datazone/errors/list_environment_blueprints_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListEnvironmentBlueprintsOutput](amazon_datazone/models/list_environment_blueprints_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListEnvironmentBlueprintsErrorBody](amazon_datazone/errors/list_environment_blueprints_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_environment_blueprint(domain_identifier: str, identifier: str, *, body: V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprint | V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprintDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateEnvironmentBlueprintOutput, UpdateEnvironmentBlueprintErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an environment blueprint in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environment_blueprints.with_raw_response.update_environment_blueprint(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateEnvironmentBlueprintOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEnvironmentBlueprintErrorBody
```

**Async**

```python
result = await async_client.environment_blueprints.with_raw_response.update_environment_blueprint(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateEnvironmentBlueprintOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEnvironmentBlueprintErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which an environment blueprint is to be updated. |
| <code>identifier</code> | <code>str</code> | The identifier of the environment blueprint to be updated. |
| <code>body</code> | <code>[V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprint](amazon_datazone/models/v2_domains_environment_blueprints_request_update_environment_blueprint.py) \| [V2DomainsEnvironmentBlueprintsRequestUpdateEnvironmentBlueprintDict](amazon_datazone/models/v2_domains_environment_blueprints_request_update_environment_blueprint.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateEnvironmentBlueprintOutput](amazon_datazone/models/update_environment_blueprint_output.py), [UpdateEnvironmentBlueprintErrorBody](amazon_datazone/errors/update_environment_blueprint_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateEnvironmentBlueprintOutput](amazon_datazone/models/update_environment_blueprint_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateEnvironmentBlueprintErrorBody](amazon_datazone/errors/update_environment_blueprint_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## EnvironmentProfiles

> Source: [EnvironmentProfiles](amazon_datazone/apis/environment_profiles.py)

<details>
<summary><code>def create_environment_profile(domain_identifier: str, *, body: V2DomainsEnvironmentProfilesRequest | V2DomainsEnvironmentProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateEnvironmentProfileOutput, CreateEnvironmentProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon DataZone environment profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environment_profiles.with_raw_response.create_environment_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateEnvironmentProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEnvironmentProfileErrorBody
```

**Async**

```python
result = await async_client.environment_profiles.with_raw_response.create_environment_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateEnvironmentProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEnvironmentProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which this environment profile is created. |
| <code>body</code> | <code>[V2DomainsEnvironmentProfilesRequest](amazon_datazone/models/v2_domains_environment_profiles_request.py) \| [V2DomainsEnvironmentProfilesRequestDict](amazon_datazone/models/v2_domains_environment_profiles_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateEnvironmentProfileOutput](amazon_datazone/models/create_environment_profile_output.py), [CreateEnvironmentProfileErrorBody](amazon_datazone/errors/create_environment_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateEnvironmentProfileOutput](amazon_datazone/models/create_environment_profile_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateEnvironmentProfileErrorBody](amazon_datazone/errors/create_environment_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_environment_profile(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteEnvironmentProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an environment profile in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environment_profiles.with_raw_response.delete_environment_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEnvironmentProfileErrorBody
```

**Async**

```python
result = await async_client.environment_profiles.with_raw_response.delete_environment_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEnvironmentProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the environment profile is deleted. |
| <code>identifier</code> | <code>str</code> | The ID of the environment profile that is deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;str, [DeleteEnvironmentProfileErrorBody](amazon_datazone/errors/delete_environment_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteEnvironmentProfileErrorBody](amazon_datazone/errors/delete_environment_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_environment_profile(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetEnvironmentProfileOutput, GetEnvironmentProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an evinronment profile in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environment_profiles.with_raw_response.get_environment_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEnvironmentProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnvironmentProfileErrorBody
```

**Async**

```python
result = await async_client.environment_profiles.with_raw_response.get_environment_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEnvironmentProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnvironmentProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which this environment profile exists. |
| <code>identifier</code> | <code>str</code> | The ID of the environment profile. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetEnvironmentProfileOutput](amazon_datazone/models/get_environment_profile_output.py), [GetEnvironmentProfileErrorBody](amazon_datazone/errors/get_environment_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetEnvironmentProfileOutput](amazon_datazone/models/get_environment_profile_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetEnvironmentProfileErrorBody](amazon_datazone/errors/get_environment_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_environment_profiles(domain_identifier: str, *, aws_account_id: str | None = None, aws_account_region: str | None = None, environment_blueprint_identifier: str | None = None, project_identifier: str | None = None, name: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListEnvironmentProfilesOutput, ListEnvironmentProfilesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists Amazon DataZone environment profiles.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environment_profiles.with_raw_response.list_environment_profiles("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEnvironmentProfilesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEnvironmentProfilesErrorBody
```

**Async**

```python
result = await async_client.environment_profiles.with_raw_response.list_environment_profiles("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEnvironmentProfilesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEnvironmentProfilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain. |
| <code>aws_account_id</code> | <code>str \| None</code> | The identifier of the Amazon Web Services account where you want to list environment profiles.<br>**Default**: <code>None</code> |
| <code>aws_account_region</code> | <code>str \| None</code> | The Amazon Web Services region where you want to list environment profiles.<br>**Default**: <code>None</code> |
| <code>environment_blueprint_identifier</code> | <code>str \| None</code> | The identifier of the blueprint that was used to create the environment profiles that you want to list.<br>**Default**: <code>None</code> |
| <code>project_identifier</code> | <code>str \| None</code> | The identifier of the Amazon DataZone project.<br>**Default**: <code>None</code> |
| <code>name</code> | <code>str \| None</code> | Value sent with the request.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of environment profiles is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of environment profiles, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListEnvironmentProfiles to list the next set of environment profiles.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of environment profiles to return in a single call to ListEnvironmentProfiles. When the number of environment profiles to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListEnvironmentProfiles to list the next set of environment profiles.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListEnvironmentProfilesOutput](amazon_datazone/models/list_environment_profiles_output.py), [ListEnvironmentProfilesErrorBody](amazon_datazone/errors/list_environment_profiles_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListEnvironmentProfilesOutput](amazon_datazone/models/list_environment_profiles_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListEnvironmentProfilesErrorBody](amazon_datazone/errors/list_environment_profiles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_environment_profile(domain_identifier: str, identifier: str, *, body: V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfile | V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfileDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateEnvironmentProfileOutput, UpdateEnvironmentProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified environment profile in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environment_profiles.with_raw_response.update_environment_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateEnvironmentProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEnvironmentProfileErrorBody
```

**Async**

```python
result = await async_client.environment_profiles.with_raw_response.update_environment_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateEnvironmentProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEnvironmentProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which an environment profile is to be updated. |
| <code>identifier</code> | <code>str</code> | The identifier of the environment profile that is to be updated. |
| <code>body</code> | <code>[V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfile](amazon_datazone/models/v2_domains_environment_profiles_request_update_environment_profile.py) \| [V2DomainsEnvironmentProfilesRequestUpdateEnvironmentProfileDict](amazon_datazone/models/v2_domains_environment_profiles_request_update_environment_profile.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateEnvironmentProfileOutput](amazon_datazone/models/update_environment_profile_output.py), [UpdateEnvironmentProfileErrorBody](amazon_datazone/errors/update_environment_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateEnvironmentProfileOutput](amazon_datazone/models/update_environment_profile_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateEnvironmentProfileErrorBody](amazon_datazone/errors/update_environment_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Environments

> Source: [Environments](amazon_datazone/apis/environments.py)

<details>
<summary><code>def create_environment(domain_identifier: str, *, body: V2DomainsEnvironmentsRequest | V2DomainsEnvironmentsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateEnvironmentOutput, CreateEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Create an Amazon DataZone environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environments.with_raw_response.create_environment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateEnvironmentOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEnvironmentErrorBody
```

**Async**

```python
result = await async_client.environments.with_raw_response.create_environment("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateEnvironmentOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which the environment is created. |
| <code>body</code> | <code>[V2DomainsEnvironmentsRequest](amazon_datazone/models/v2_domains_environments_request.py) \| [V2DomainsEnvironmentsRequestDict](amazon_datazone/models/v2_domains_environments_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateEnvironmentOutput](amazon_datazone/models/create_environment_output.py), [CreateEnvironmentErrorBody](amazon_datazone/errors/create_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateEnvironmentOutput](amazon_datazone/models/create_environment_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateEnvironmentErrorBody](amazon_datazone/errors/create_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_environment(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an environment in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environments.with_raw_response.delete_environment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEnvironmentErrorBody
```

**Async**

```python
result = await async_client.environments.with_raw_response.delete_environment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the environment is deleted. |
| <code>identifier</code> | <code>str</code> | The identifier of the environment that is to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;str, [DeleteEnvironmentErrorBody](amazon_datazone/errors/delete_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteEnvironmentErrorBody](amazon_datazone/errors/delete_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_environment(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetEnvironmentOutput, GetEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an Amazon DataZone environment.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environments.with_raw_response.get_environment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEnvironmentOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnvironmentErrorBody
```

**Async**

```python
result = await async_client.environments.with_raw_response.get_environment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEnvironmentOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain where the environment exists. |
| <code>identifier</code> | <code>str</code> | The ID of the Amazon DataZone environment. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetEnvironmentOutput](amazon_datazone/models/get_environment_output.py), [GetEnvironmentErrorBody](amazon_datazone/errors/get_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetEnvironmentOutput](amazon_datazone/models/get_environment_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetEnvironmentErrorBody](amazon_datazone/errors/get_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_environments(domain_identifier: str, project_identifier: str, *, aws_account_id: str | None = None, status: StatusListEnvironmentsOrStr | None = None, aws_account_region: str | None = None, environment_profile_identifier: str | None = None, environment_blueprint_identifier: str | None = None, provider: str | None = None, name: str | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListEnvironmentsOutput, ListEnvironmentsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists Amazon DataZone environments.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environments.with_raw_response.list_environments("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEnvironmentsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEnvironmentsErrorBody
```

**Async**

```python
result = await async_client.environments.with_raw_response.list_environments(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEnvironmentsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEnvironmentsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain. |
| <code>project_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone project. |
| <code>aws_account_id</code> | <code>str \| None</code> | The identifier of the Amazon Web Services account where you want to list environments.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusListEnvironmentsOrStr](amazon_datazone/models/enums/status_list_environments.py) \| None</code> | The status of the environments that you want to list.<br>**Default**: <code>None</code> |
| <code>aws_account_region</code> | <code>str \| None</code> | The Amazon Web Services region where you want to list environments.<br>**Default**: <code>None</code> |
| <code>environment_profile_identifier</code> | <code>str \| None</code> | The identifier of the environment profile.<br>**Default**: <code>None</code> |
| <code>environment_blueprint_identifier</code> | <code>str \| None</code> | The identifier of the Amazon DataZone blueprint.<br>**Default**: <code>None</code> |
| <code>provider</code> | <code>str \| None</code> | The provider of the environment.<br>**Default**: <code>None</code> |
| <code>name</code> | <code>str \| None</code> | The name of the environment.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of environments to return in a single call to ListEnvironments. When the number of environments to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListEnvironments to list the next set of environments.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of environments is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of environments, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListEnvironments to list the next set of environments.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListEnvironmentsOutput](amazon_datazone/models/list_environments_output.py), [ListEnvironmentsErrorBody](amazon_datazone/errors/list_environments_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListEnvironmentsOutput](amazon_datazone/models/list_environments_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListEnvironmentsErrorBody](amazon_datazone/errors/list_environments_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_environment(domain_identifier: str, identifier: str, *, body: V2DomainsEnvironmentsRequestUpdateEnvironment | V2DomainsEnvironmentsRequestUpdateEnvironmentDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateEnvironmentOutput, UpdateEnvironmentErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified environment in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.environments.with_raw_response.update_environment("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateEnvironmentOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEnvironmentErrorBody
```

**Async**

```python
result = await async_client.environments.with_raw_response.update_environment(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateEnvironmentOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateEnvironmentErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the domain in which the environment is to be updated. |
| <code>identifier</code> | <code>str</code> | The identifier of the environment that is to be updated. |
| <code>body</code> | <code>[V2DomainsEnvironmentsRequestUpdateEnvironment](amazon_datazone/models/v2_domains_environments_request_update_environment.py) \| [V2DomainsEnvironmentsRequestUpdateEnvironmentDict](amazon_datazone/models/v2_domains_environments_request_update_environment.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateEnvironmentOutput](amazon_datazone/models/update_environment_output.py), [UpdateEnvironmentErrorBody](amazon_datazone/errors/update_environment_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateEnvironmentOutput](amazon_datazone/models/update_environment_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateEnvironmentErrorBody](amazon_datazone/errors/update_environment_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Filters

> Source: [Filters](amazon_datazone/apis/filters.py)

<details>
<summary><code>def create_asset_filter(domain_identifier: str, asset_identifier: str, *, body: V2DomainsAssetsFiltersRequest | V2DomainsAssetsFiltersRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAssetFilterOutput, CreateAssetFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a data asset filter. Asset filters provide a sophisticated way to create controlled views of data assets by selecting specific columns or applying row-level filters. This capability is crucial for organizations that need to share data while maintaining security and privacy controls. For example, your database might be filtered to show only non-PII fields to certain users, or sales data might be filtered by region for different regional teams. Asset filters enable fine-grained access control while maintaining a single source of truth. Prerequisites: A valid domain (--domain-identifier) must exist. A data asset (--asset-identifier) must already be created under that domain. The asset must have the referenced columns available in its schema for column-based filtering. You cannot specify both (columnConfiguration, rowConfiguration)at the same time.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filters.with_raw_response.create_asset_filter("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAssetFilterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAssetFilterErrorBody
```

**Async**

```python
result = await async_client.filters.with_raw_response.create_asset_filter("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAssetFilterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAssetFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain in which you want to create an asset filter. |
| <code>asset_identifier</code> | <code>str</code> | The ID of the data asset. |
| <code>body</code> | <code>[V2DomainsAssetsFiltersRequest](amazon_datazone/models/v2_domains_assets_filters_request.py) \| [V2DomainsAssetsFiltersRequestDict](amazon_datazone/models/v2_domains_assets_filters_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateAssetFilterOutput](amazon_datazone/models/create_asset_filter_output.py), [CreateAssetFilterErrorBody](amazon_datazone/errors/create_asset_filter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAssetFilterOutput](amazon_datazone/models/create_asset_filter_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAssetFilterErrorBody](amazon_datazone/errors/create_asset_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_asset_filter(domain_identifier: str, asset_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteAssetFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes an asset filter. Prerequisites: The asset filter must exist. The domain and asset must not have been deleted. Ensure the --identifier refers to a valid filter ID.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filters.with_raw_response.delete_asset_filter(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAssetFilterErrorBody
```

**Async**

```python
result = await async_client.filters.with_raw_response.delete_asset_filter(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteAssetFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to delete an asset filter. |
| <code>asset_identifier</code> | <code>str</code> | The ID of the data asset. |
| <code>identifier</code> | <code>str</code> | The ID of the asset filter that you want to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;str, [DeleteAssetFilterErrorBody](amazon_datazone/errors/delete_asset_filter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteAssetFilterErrorBody](amazon_datazone/errors/delete_asset_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_asset_filter(domain_identifier: str, asset_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetAssetFilterOutput, GetAssetFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an asset filter. Prerequisites: Domain (--domain-identifier), asset (--asset-identifier), and filter (--identifier) must all exist. The asset filter should not have been deleted. The asset must still exist (since the filter is linked to it).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filters.with_raw_response.get_asset_filter(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAssetFilterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAssetFilterErrorBody
```

**Async**

```python
result = await async_client.filters.with_raw_response.get_asset_filter(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetAssetFilterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetAssetFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to get an asset filter. |
| <code>asset_identifier</code> | <code>str</code> | The ID of the data asset. |
| <code>identifier</code> | <code>str</code> | The ID of the asset filter. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetAssetFilterOutput](amazon_datazone/models/get_asset_filter_output.py), [GetAssetFilterErrorBody](amazon_datazone/errors/get_asset_filter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetAssetFilterOutput](amazon_datazone/models/get_asset_filter_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetAssetFilterErrorBody](amazon_datazone/errors/get_asset_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_asset_filters(domain_identifier: str, asset_identifier: str, *, status: StatusListAssetFiltersOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAssetFiltersOutput, ListAssetFiltersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists asset filters. Prerequisites: A valid domain and asset must exist. The asset must have at least one filter created to return results.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filters.with_raw_response.list_asset_filters("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAssetFiltersOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssetFiltersErrorBody
```

**Async**

```python
result = await async_client.filters.with_raw_response.list_asset_filters("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAssetFiltersOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssetFiltersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to list asset filters. |
| <code>asset_identifier</code> | <code>str</code> | The ID of the data asset. |
| <code>status</code> | <code>[StatusListAssetFiltersOrStr](amazon_datazone/models/enums/status_list_asset_filters.py) \| None</code> | The status of the asset filter.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of asset filters is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of asset filters, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListAssetFilters to list the next set of asset filters.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of asset filters to return in a single call to ListAssetFilters. When the number of asset filters to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListAssetFilters to list the next set of asset filters.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListAssetFiltersOutput](amazon_datazone/models/list_asset_filters_output.py), [ListAssetFiltersErrorBody](amazon_datazone/errors/list_asset_filters_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAssetFiltersOutput](amazon_datazone/models/list_asset_filters_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAssetFiltersErrorBody](amazon_datazone/errors/list_asset_filters_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_asset_filter(domain_identifier: str, asset_identifier: str, identifier: str, *, body: V2DomainsAssetsFiltersIdentifierRequest | V2DomainsAssetsFiltersIdentifierRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateAssetFilterOutput, UpdateAssetFilterErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates an asset filter. Prerequisites: The domain, asset, and asset filter identifier must all exist. The asset must contain the columns being referenced in the update. If applying a row filter, ensure the column referenced in the expression exists in the asset schema.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.filters.with_raw_response.update_asset_filter(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAssetFilterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAssetFilterErrorBody
```

**Async**

```python
result = await async_client.filters.with_raw_response.update_asset_filter(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateAssetFilterOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateAssetFilterErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to update an asset filter. |
| <code>asset_identifier</code> | <code>str</code> | The ID of the data asset. |
| <code>identifier</code> | <code>str</code> | The ID of the asset filter. |
| <code>body</code> | <code>[V2DomainsAssetsFiltersIdentifierRequest](amazon_datazone/models/v2_domains_assets_filters_identifier_request.py) \| [V2DomainsAssetsFiltersIdentifierRequestDict](amazon_datazone/models/v2_domains_assets_filters_identifier_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateAssetFilterOutput](amazon_datazone/models/update_asset_filter_output.py), [UpdateAssetFilterErrorBody](amazon_datazone/errors/update_asset_filter_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateAssetFilterOutput](amazon_datazone/models/update_asset_filter_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateAssetFilterErrorBody](amazon_datazone/errors/update_asset_filter_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## FormTypes

> Source: [FormTypes](amazon_datazone/apis/form_types.py)

<details>
<summary><code>def create_form_type(domain_identifier: str, *, body: V2DomainsFormTypesRequest | V2DomainsFormTypesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateFormTypeOutput, CreateFormTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a metadata form type. Prerequisites: The domain must exist and be in an ENABLED state. The owning project must exist and be accessible. The name must be unique within the domain. For custom form types, to indicate that a field should be searchable, annotate it with @amazon.datazone#searchable. By default, searchable fields are indexed for semantic search, where related query terms will match the attribute value even if they are not stemmed or keyword matches. To indicate that a field should be indexed for lexical search (which disables semantic search but supports stemmed and partial matches), annotate it with @amazon.datazone#searchable(modes:["LEXICAL"]). To indicate that a field should be indexed for technical identifier search (for more information on technical identifier search, see: https://aws.amazon.com/blogs/big-data/streamline-data-discovery-with-precise-technical-identifier-search-in-amazon-sagemaker-unified-studio/), annotate it with @amazon.datazone#searchable(modes:["TECHNICAL"]). To denote that a field will store glossary term ids (which are filterable via the Search/SearchListings APIs), annotate it with @amazon.datazone#glossaryterm("${GLOSSARY_ID}"), where

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.form_types.with_raw_response.create_form_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFormTypeOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFormTypeErrorBody
```

**Async**

```python
result = await async_client.form_types.with_raw_response.create_form_type("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateFormTypeOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateFormTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which this metadata form type is created. |
| <code>body</code> | <code>[V2DomainsFormTypesRequest](amazon_datazone/models/v2_domains_form_types_request.py) \| [V2DomainsFormTypesRequestDict](amazon_datazone/models/v2_domains_form_types_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateFormTypeOutput](amazon_datazone/models/create_form_type_output.py), [CreateFormTypeErrorBody](amazon_datazone/errors/create_form_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateFormTypeOutput](amazon_datazone/models/create_form_type_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateFormTypeErrorBody](amazon_datazone/errors/create_form_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_form_type(domain_identifier: str, form_type_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteFormTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes and metadata form type in Amazon DataZone. Prerequisites: The form type must exist in the domain. The form type must not be in use by any asset types or assets. The domain must be valid and accessible. User must have delete permissions on the form type. Any dependencies (such as linked asset types) must be removed first.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.form_types.with_raw_response.delete_form_type("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFormTypeErrorBody
```

**Async**

```python
result = await async_client.form_types.with_raw_response.delete_form_type("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteFormTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the metadata form type is deleted. |
| <code>form_type_identifier</code> | <code>str</code> | The ID of the metadata form type that is deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteFormTypeErrorBody](amazon_datazone/errors/delete_form_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteFormTypeErrorBody](amazon_datazone/errors/delete_form_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_form_type(domain_identifier: str, form_type_identifier: str, *, revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetFormTypeOutput, GetFormTypeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a metadata form type in Amazon DataZone. Form types define the structure and validation rules for collecting metadata about assets in Amazon DataZone. They act as templates that ensure consistent metadata capture across similar types of assets, while allowing for customization to meet specific organizational needs. Form types can include required fields, validation rules, and dependencies, helping maintain high-quality metadata that makes data assets more discoverable and usable. The form type with the specified identifier must exist in the given domain. The domain must be valid and active. User must have permission on the form type. The form type should not be deleted or in an invalid state. One use case for this API is to determine whether a form field is indexed for search. A searchable field will be annotated with @amazon.datazone#searchable. By default, searchable fields are indexed for semantic search, where related query terms will match the attribute value even if they are not stemmed or keyword matches. If a field is indexed technical identifier search, it will be annotated with @amazon.datazone#searchable(modes:["TECHNICAL"]). If a field is indexed for lexical search

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.form_types.with_raw_response.get_form_type("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFormTypeOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFormTypeErrorBody
```

**Async**

```python
result = await async_client.form_types.with_raw_response.get_form_type("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetFormTypeOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetFormTypeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which this metadata form type exists. |
| <code>form_type_identifier</code> | <code>str</code> | The ID of the metadata form type. |
| <code>revision</code> | <code>str \| None</code> | The revision of this metadata form type.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetFormTypeOutput](amazon_datazone/models/get_form_type_output.py), [GetFormTypeErrorBody](amazon_datazone/errors/get_form_type_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetFormTypeOutput](amazon_datazone/models/get_form_type_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetFormTypeErrorBody](amazon_datazone/errors/get_form_type_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Glossaries

> Source: [Glossaries](amazon_datazone/apis/glossaries.py)

<details>
<summary><code>def create_glossary(domain_identifier: str, *, body: V2DomainsGlossariesRequest | V2DomainsGlossariesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateGlossaryOutput, CreateGlossaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon DataZone business glossary. Specifies that this is a create glossary policy. A glossary serves as the central repository for business terminology and definitions within an organization. It helps establish and maintain a common language across different departments and teams, reducing miscommunication and ensuring consistent interpretation of business concepts. Glossaries can include hierarchical relationships between terms, cross-references, and links to actual data assets, making them invaluable for both business users and technical teams trying to understand and use data correctly. Prerequisites: Domain must exist and be in an active state. Owning project must exist and be accessible by the caller. The glossary name must be unique within the domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.glossaries.with_raw_response.create_glossary("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGlossaryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGlossaryErrorBody
```

**Async**

```python
result = await async_client.glossaries.with_raw_response.create_glossary("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGlossaryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGlossaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which this business glossary is created. |
| <code>body</code> | <code>[V2DomainsGlossariesRequest](amazon_datazone/models/v2_domains_glossaries_request.py) \| [V2DomainsGlossariesRequestDict](amazon_datazone/models/v2_domains_glossaries_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateGlossaryOutput](amazon_datazone/models/create_glossary_output.py), [CreateGlossaryErrorBody](amazon_datazone/errors/create_glossary_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateGlossaryOutput](amazon_datazone/models/create_glossary_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateGlossaryErrorBody](amazon_datazone/errors/create_glossary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_glossary(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteGlossaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a business glossary in Amazon DataZone. Prerequisites: The glossary must be in DISABLED state. The glossary must not have any glossary terms associated with it. The glossary must exist in the specified domain. The caller must have the datazone:DeleteGlossary permission in the domain and glossary. Glossary should not be linked to any active metadata forms.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.glossaries.with_raw_response.delete_glossary("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGlossaryErrorBody
```

**Async**

```python
result = await async_client.glossaries.with_raw_response.delete_glossary("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGlossaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the business glossary is deleted. |
| <code>identifier</code> | <code>str</code> | The ID of the business glossary that is deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteGlossaryErrorBody](amazon_datazone/errors/delete_glossary_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteGlossaryErrorBody](amazon_datazone/errors/delete_glossary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_glossary(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetGlossaryOutput, GetGlossaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a business glossary in Amazon DataZone. Prerequisites: The specified glossary ID must exist and be associated with the given domain. The caller must have the datazone:GetGlossary permission on the domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.glossaries.with_raw_response.get_glossary("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGlossaryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGlossaryErrorBody
```

**Async**

```python
result = await async_client.glossaries.with_raw_response.get_glossary("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGlossaryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGlossaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which this business glossary exists. |
| <code>identifier</code> | <code>str</code> | The ID of the business glossary. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetGlossaryOutput](amazon_datazone/models/get_glossary_output.py), [GetGlossaryErrorBody](amazon_datazone/errors/get_glossary_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetGlossaryOutput](amazon_datazone/models/get_glossary_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetGlossaryErrorBody](amazon_datazone/errors/get_glossary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_glossary(domain_identifier: str, identifier: str, *, body: V2DomainsGlossariesRequestUpdateGlossary | V2DomainsGlossariesRequestUpdateGlossaryDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateGlossaryOutput, UpdateGlossaryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the business glossary in Amazon DataZone. Prerequisites: The glossary must exist in the given domain. The caller must have the datazone:UpdateGlossary permission to update it. When updating the name, the new name must be unique within the domain. The glossary must not be deleted or in a terminal state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.glossaries.with_raw_response.update_glossary("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateGlossaryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGlossaryErrorBody
```

**Async**

```python
result = await async_client.glossaries.with_raw_response.update_glossary("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateGlossaryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGlossaryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which a business glossary is to be updated. |
| <code>identifier</code> | <code>str</code> | The identifier of the business glossary to be updated. |
| <code>body</code> | <code>[V2DomainsGlossariesRequestUpdateGlossary](amazon_datazone/models/v2_domains_glossaries_request_update_glossary.py) \| [V2DomainsGlossariesRequestUpdateGlossaryDict](amazon_datazone/models/v2_domains_glossaries_request_update_glossary.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateGlossaryOutput](amazon_datazone/models/update_glossary_output.py), [UpdateGlossaryErrorBody](amazon_datazone/errors/update_glossary_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateGlossaryOutput](amazon_datazone/models/update_glossary_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateGlossaryErrorBody](amazon_datazone/errors/update_glossary_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## GlossaryTerms

> Source: [GlossaryTerms](amazon_datazone/apis/glossary_terms.py)

<details>
<summary><code>def create_glossary_term(domain_identifier: str, *, body: V2DomainsGlossaryTermsRequest | V2DomainsGlossaryTermsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateGlossaryTermOutput, CreateGlossaryTermErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a business glossary term. A glossary term represents an individual entry within the Amazon DataZone glossary, serving as a standardized definition for a specific business concept or data element. Each term can include rich metadata such as detailed definitions, synonyms, related terms, and usage examples. Glossary terms can be linked directly to data assets, providing business context to technical data elements. This linking capability helps users understand the business meaning of data fields and ensures consistent interpretation across different systems and teams. Terms can also have relationships with other terms, creating a semantic network that reflects the complexity of business concepts. Prerequisites: Domain must exist. Glossary must exist. The term name must be unique within the glossary. Ensure term does not conflict with existing terms in hierarchy.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.glossary_terms.with_raw_response.create_glossary_term("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGlossaryTermOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGlossaryTermErrorBody
```

**Async**

```python
result = await async_client.glossary_terms.with_raw_response.create_glossary_term("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGlossaryTermOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGlossaryTermErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which this business glossary term is created. |
| <code>body</code> | <code>[V2DomainsGlossaryTermsRequest](amazon_datazone/models/v2_domains_glossary_terms_request.py) \| [V2DomainsGlossaryTermsRequestDict](amazon_datazone/models/v2_domains_glossary_terms_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateGlossaryTermOutput](amazon_datazone/models/create_glossary_term_output.py), [CreateGlossaryTermErrorBody](amazon_datazone/errors/create_glossary_term_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateGlossaryTermOutput](amazon_datazone/models/create_glossary_term_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateGlossaryTermErrorBody](amazon_datazone/errors/create_glossary_term_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_glossary_term(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteGlossaryTermErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a business glossary term in Amazon DataZone. Prerequisites: Glossary term must exist and be active. The term must not be linked to other assets or child terms. Caller must have delete permissions in the domain/glossary. Ensure all associations (such as to assets or parent terms) are removed before deletion.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.glossary_terms.with_raw_response.delete_glossary_term("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGlossaryTermErrorBody
```

**Async**

```python
result = await async_client.glossary_terms.with_raw_response.delete_glossary_term(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteGlossaryTermErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the business glossary term is deleted. |
| <code>identifier</code> | <code>str</code> | The ID of the business glossary term that is deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteGlossaryTermErrorBody](amazon_datazone/errors/delete_glossary_term_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteGlossaryTermErrorBody](amazon_datazone/errors/delete_glossary_term_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_glossary_term(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetGlossaryTermOutput, GetGlossaryTermErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a business glossary term in Amazon DataZone. Prerequisites: Glossary term with identifier must exist in the domain. User must have permission on the glossary term. Domain must be accessible and active.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.glossary_terms.with_raw_response.get_glossary_term("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGlossaryTermOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGlossaryTermErrorBody
```

**Async**

```python
result = await async_client.glossary_terms.with_raw_response.get_glossary_term(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGlossaryTermOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGlossaryTermErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which this business glossary term exists. |
| <code>identifier</code> | <code>str</code> | The ID of the business glossary term. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetGlossaryTermOutput](amazon_datazone/models/get_glossary_term_output.py), [GetGlossaryTermErrorBody](amazon_datazone/errors/get_glossary_term_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetGlossaryTermOutput](amazon_datazone/models/get_glossary_term_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetGlossaryTermErrorBody](amazon_datazone/errors/get_glossary_term_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_glossary_term(domain_identifier: str, identifier: str, *, body: V2DomainsGlossaryTermsRequestUpdateGlossaryTerm | V2DomainsGlossaryTermsRequestUpdateGlossaryTermDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateGlossaryTermOutput, UpdateGlossaryTermErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a business glossary term in Amazon DataZone. Prerequisites: Glossary term must exist in the specified domain. New name must not conflict with existing terms in the same glossary. User must have permissions on the term. The term must not be in DELETED status.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.glossary_terms.with_raw_response.update_glossary_term("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateGlossaryTermOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGlossaryTermErrorBody
```

**Async**

```python
result = await async_client.glossary_terms.with_raw_response.update_glossary_term(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateGlossaryTermOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGlossaryTermErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which a business glossary term is to be updated. |
| <code>identifier</code> | <code>str</code> | The identifier of the business glossary term that is to be updated. |
| <code>body</code> | <code>[V2DomainsGlossaryTermsRequestUpdateGlossaryTerm](amazon_datazone/models/v2_domains_glossary_terms_request_update_glossary_term.py) \| [V2DomainsGlossaryTermsRequestUpdateGlossaryTermDict](amazon_datazone/models/v2_domains_glossary_terms_request_update_glossary_term.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateGlossaryTermOutput](amazon_datazone/models/update_glossary_term_output.py), [UpdateGlossaryTermErrorBody](amazon_datazone/errors/update_glossary_term_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateGlossaryTermOutput](amazon_datazone/models/update_glossary_term_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateGlossaryTermErrorBody](amazon_datazone/errors/update_glossary_term_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## GroupProfiles

> Source: [GroupProfiles](amazon_datazone/apis/group_profiles.py)

<details>
<summary><code>def create_group_profile(domain_identifier: str, *, body: V2DomainsGroupProfilesRequest | V2DomainsGroupProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateGroupProfileOutput, CreateGroupProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a group profile in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.group_profiles.with_raw_response.create_group_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGroupProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGroupProfileErrorBody
```

**Async**

```python
result = await async_client.group_profiles.with_raw_response.create_group_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateGroupProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateGroupProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which the group profile is created. |
| <code>body</code> | <code>[V2DomainsGroupProfilesRequest](amazon_datazone/models/v2_domains_group_profiles_request.py) \| [V2DomainsGroupProfilesRequestDict](amazon_datazone/models/v2_domains_group_profiles_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateGroupProfileOutput](amazon_datazone/models/create_group_profile_output.py), [CreateGroupProfileErrorBody](amazon_datazone/errors/create_group_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateGroupProfileOutput](amazon_datazone/models/create_group_profile_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateGroupProfileErrorBody](amazon_datazone/errors/create_group_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_group_profile(domain_identifier: str, group_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetGroupProfileOutput, GetGroupProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a group profile in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.group_profiles.with_raw_response.get_group_profile("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGroupProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupProfileErrorBody
```

**Async**

```python
result = await async_client.group_profiles.with_raw_response.get_group_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetGroupProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetGroupProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which the group profile exists. |
| <code>group_identifier</code> | <code>str</code> | The identifier of the group profile. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetGroupProfileOutput](amazon_datazone/models/get_group_profile_output.py), [GetGroupProfileErrorBody](amazon_datazone/errors/get_group_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetGroupProfileOutput](amazon_datazone/models/get_group_profile_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetGroupProfileErrorBody](amazon_datazone/errors/get_group_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_group_profile(domain_identifier: str, group_identifier: str, *, body: V2DomainsGroupProfilesRequestUpdateGroupProfile | V2DomainsGroupProfilesRequestUpdateGroupProfileDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateGroupProfileOutput, UpdateGroupProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified group profile in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.group_profiles.with_raw_response.update_group_profile("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateGroupProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGroupProfileErrorBody
```

**Async**

```python
result = await async_client.group_profiles.with_raw_response.update_group_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateGroupProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateGroupProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which a group profile is updated. |
| <code>group_identifier</code> | <code>str</code> | The identifier of the group profile that is updated. |
| <code>body</code> | <code>[V2DomainsGroupProfilesRequestUpdateGroupProfile](amazon_datazone/models/v2_domains_group_profiles_request_update_group_profile.py) \| [V2DomainsGroupProfilesRequestUpdateGroupProfileDict](amazon_datazone/models/v2_domains_group_profiles_request_update_group_profile.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateGroupProfileOutput](amazon_datazone/models/update_group_profile_output.py), [UpdateGroupProfileErrorBody](amazon_datazone/errors/update_group_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateGroupProfileOutput](amazon_datazone/models/update_group_profile_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateGroupProfileErrorBody](amazon_datazone/errors/update_group_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Lineage

> Source: [Lineage](amazon_datazone/apis/lineage.py)

<details>
<summary><code>def delete_lineage_event(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteLineageEventOutput, DeleteLineageEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified lineage event.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lineage.with_raw_response.delete_lineage_event("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteLineageEventOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLineageEventErrorBody
```

**Async**

```python
result = await async_client.lineage.with_raw_response.delete_lineage_event("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteLineageEventOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteLineageEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain. |
| <code>identifier</code> | <code>str</code> | The ID of the lineage event. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[DeleteLineageEventOutput](amazon_datazone/models/delete_lineage_event_output.py), [DeleteLineageEventErrorBody](amazon_datazone/errors/delete_lineage_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteLineageEventOutput](amazon_datazone/models/delete_lineage_event_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteLineageEventErrorBody](amazon_datazone/errors/delete_lineage_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lineage_event(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetLineageEventOutput, GetLineageEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Describes the lineage event.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lineage.with_raw_response.get_lineage_event("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLineageEventOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLineageEventErrorBody
```

**Async**

```python
result = await async_client.lineage.with_raw_response.get_lineage_event("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLineageEventOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLineageEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain. |
| <code>identifier</code> | <code>str</code> | The ID of the lineage event. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetLineageEventOutput](amazon_datazone/models/get_lineage_event_output.py), [GetLineageEventErrorBody](amazon_datazone/errors/get_lineage_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetLineageEventOutput](amazon_datazone/models/get_lineage_event_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetLineageEventErrorBody](amazon_datazone/errors/get_lineage_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_lineage_node(domain_identifier: str, identifier: str, *, timestamp: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetLineageNodeOutput, GetLineageNodeErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the data lineage node.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lineage.with_raw_response.get_lineage_node("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLineageNodeOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLineageNodeErrorBody
```

**Async**

```python
result = await async_client.lineage.with_raw_response.get_lineage_node("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetLineageNodeOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetLineageNodeErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain in which you want to get the data lineage node. |
| <code>identifier</code> | <code>str</code> | The ID of the data lineage node that you want to get. Both, a lineage node identifier generated by Amazon DataZone and a sourceIdentifier of the lineage node are supported. If sourceIdentifier is greater than 1800 characters, you can use lineage node identifier generated by Amazon DataZone to get the node details. |
| <code>timestamp</code> | <code>str \| None</code> | The event time stamp for which you want to get the data lineage node.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetLineageNodeOutput](amazon_datazone/models/get_lineage_node_output.py), [GetLineageNodeErrorBody](amazon_datazone/errors/get_lineage_node_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetLineageNodeOutput](amazon_datazone/models/get_lineage_node_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetLineageNodeErrorBody](amazon_datazone/errors/get_lineage_node_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_lineage_events(domain_identifier: str, *, max_results: int | None = None, timestamp_after: str | None = None, timestamp_before: str | None = None, processing_status: ProcessingStatusListLineageEventsOrStr | None = None, sort_order: SortOrderOrStr | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListLineageEventsOutput, ListLineageEventsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists lineage events.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lineage.with_raw_response.list_lineage_events("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLineageEventsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLineageEventsErrorBody
```

**Async**

```python
result = await async_client.lineage.with_raw_response.list_lineage_events("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLineageEventsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLineageEventsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to list lineage events. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of lineage events to return in a single call to ListLineageEvents. When the number of lineage events to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListLineageEvents to list the next set of lineage events.<br>**Default**: <code>None</code> |
| <code>timestamp_after</code> | <code>str \| None</code> | The after timestamp of a lineage event.<br>**Default**: <code>None</code> |
| <code>timestamp_before</code> | <code>str \| None</code> | The before timestamp of a lineage event.<br>**Default**: <code>None</code> |
| <code>processing_status</code> | <code>[ProcessingStatusListLineageEventsOrStr](amazon_datazone/models/enums/processing_status_list_lineage_events.py) \| None</code> | The processing status of a lineage event.<br>**Default**: <code>None</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](amazon_datazone/models/enums/sort_order.py) \| None</code> | The sort order of the lineage events.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of lineage events is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of lineage events, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListLineageEvents to list the next set of lineage events.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListLineageEventsOutput](amazon_datazone/models/list_lineage_events_output.py), [ListLineageEventsErrorBody](amazon_datazone/errors/list_lineage_events_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListLineageEventsOutput](amazon_datazone/models/list_lineage_events_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListLineageEventsErrorBody](amazon_datazone/errors/list_lineage_events_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_lineage_event(domain_identifier: str, *, client_token: str | None = None, body: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PostLineageEventOutput, PostLineageEventErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Posts a data lineage event.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.lineage.with_raw_response.post_lineage_event("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PostLineageEventOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostLineageEventErrorBody
```

**Async**

```python
result = await async_client.lineage.with_raw_response.post_lineage_event("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PostLineageEventOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostLineageEventErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to post a data lineage event. |
| <code>client_token</code> | <code>str \| None</code> | A unique, case-sensitive identifier that is provided to ensure the idempotency of the request.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>str \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[PostLineageEventOutput](amazon_datazone/models/post_lineage_event_output.py), [PostLineageEventErrorBody](amazon_datazone/errors/post_lineage_event_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PostLineageEventOutput](amazon_datazone/models/post_lineage_event_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[PostLineageEventErrorBody](amazon_datazone/errors/post_lineage_event_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Listings

> Source: [Listings](amazon_datazone/apis/listings.py)

<details>
<summary><code>def create_listing_change_set(domain_identifier: str, *, body: V2DomainsListingsChangeSetRequest | V2DomainsListingsChangeSetRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateListingChangeSetOutput, CreateListingChangeSetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Publishes a listing (a record of an asset at a given time) or removes a listing from the catalog.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.listings.with_raw_response.create_listing_change_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateListingChangeSetOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateListingChangeSetErrorBody
```

**Async**

```python
result = await async_client.listings.with_raw_response.create_listing_change_set("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateListingChangeSetOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateListingChangeSetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain. |
| <code>body</code> | <code>[V2DomainsListingsChangeSetRequest](amazon_datazone/models/v2_domains_listings_change_set_request.py) \| [V2DomainsListingsChangeSetRequestDict](amazon_datazone/models/v2_domains_listings_change_set_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateListingChangeSetOutput](amazon_datazone/models/create_listing_change_set_output.py), [CreateListingChangeSetErrorBody](amazon_datazone/errors/create_listing_change_set_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateListingChangeSetOutput](amazon_datazone/models/create_listing_change_set_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateListingChangeSetErrorBody](amazon_datazone/errors/create_listing_change_set_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_listing(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteListingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a listing (a record of an asset at a given time).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.listings.with_raw_response.delete_listing("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteListingErrorBody
```

**Async**

```python
result = await async_client.listings.with_raw_response.delete_listing("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteListingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain. |
| <code>identifier</code> | <code>str</code> | The ID of the listing to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteListingErrorBody](amazon_datazone/errors/delete_listing_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteListingErrorBody](amazon_datazone/errors/delete_listing_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_listing(domain_identifier: str, identifier: str, *, listing_revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetListingOutput, GetListingErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a listing (a record of an asset at a given time). If you specify a listing version, only details that are specific to that version are returned.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.listings.with_raw_response.get_listing("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetListingOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetListingErrorBody
```

**Async**

```python
result = await async_client.listings.with_raw_response.get_listing("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetListingOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetListingErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain. |
| <code>identifier</code> | <code>str</code> | The ID of the listing. |
| <code>listing_revision</code> | <code>str \| None</code> | The revision of the listing.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetListingOutput](amazon_datazone/models/get_listing_output.py), [GetListingErrorBody](amazon_datazone/errors/get_listing_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetListingOutput](amazon_datazone/models/get_listing_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetListingErrorBody](amazon_datazone/errors/get_listing_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_listings(domain_identifier: str, *, body: V2DomainsListingsSearchRequest | V2DomainsListingsSearchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchListingsOutput, SearchListingsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Searches listings in Amazon DataZone. SearchListings is a powerful capability that enables users to discover and explore published assets and data products across their organization. It provides both basic and advanced search functionality, allowing users to find resources based on names, descriptions, metadata, and other attributes. SearchListings also supports filtering using various criteria such as creation date, owner, or status. This API is essential for making the wealth of data resources in an organization discoverable and usable, helping users find the right data for their needs quickly and efficiently. SearchListings returns results in a paginated format. When the result set is large, the response will include a nextToken, which can be used to retrieve the next page of results. The SearchListings API gives users flexibility in specifying what kind of search is run. To run a standard free-text search, the searchText parameter must be supplied. By default, all searchable fields are indexed for semantic search and will return semantic matches for SearchListings queries. To prevent semantic search indexing for a custom form attribute, see the CreateFormType API documentation.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.listings.with_raw_response.search_listings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchListingsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchListingsErrorBody
```

**Async**

```python
result = await async_client.listings.with_raw_response.search_listings("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchListingsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchListingsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the domain in which to search listings. |
| <code>body</code> | <code>[V2DomainsListingsSearchRequest](amazon_datazone/models/v2_domains_listings_search_request.py) \| [V2DomainsListingsSearchRequestDict](amazon_datazone/models/v2_domains_listings_search_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[SearchListingsOutput](amazon_datazone/models/search_listings_output.py), [SearchListingsErrorBody](amazon_datazone/errors/search_listings_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchListingsOutput](amazon_datazone/models/search_listings_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchListingsErrorBody](amazon_datazone/errors/search_listings_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## MetadataGenerationRuns

> Source: [MetadataGenerationRuns](amazon_datazone/apis/metadata_generation_runs.py)

<details>
<summary><code>def get_metadata_generation_run(domain_identifier: str, identifier: str, *, type_: TypeVariantVipskwOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetMetadataGenerationRunOutput, GetMetadataGenerationRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a metadata generation run in Amazon DataZone. Prerequisites: Valid domain and run identifier. The metadata generation run must exist. User must have read access to the metadata run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata_generation_runs.with_raw_response.get_metadata_generation_run(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMetadataGenerationRunOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMetadataGenerationRunErrorBody
```

**Async**

```python
result = await async_client.metadata_generation_runs.with_raw_response.get_metadata_generation_run(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetMetadataGenerationRunOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetMetadataGenerationRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain the metadata generation run of which you want to get. |
| <code>identifier</code> | <code>str</code> | The identifier of the metadata generation run. |
| <code>type_</code> | <code>[TypeVariantVipskwOrStr](amazon_datazone/models/enums/type_variant_vipskw.py) \| None</code> | The type of the metadata generation run.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetMetadataGenerationRunOutput](amazon_datazone/models/get_metadata_generation_run_output.py), [GetMetadataGenerationRunErrorBody](amazon_datazone/errors/get_metadata_generation_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetMetadataGenerationRunOutput](amazon_datazone/models/get_metadata_generation_run_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetMetadataGenerationRunErrorBody](amazon_datazone/errors/get_metadata_generation_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_metadata_generation_runs(domain_identifier: str, *, status: StatusListMetadataGenerationRunsOrStr | None = None, type_: TypeVariantVipskwOrStr | None = None, next_token: str | None = None, max_results: int | None = None, target_identifier: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListMetadataGenerationRunsOutput, ListMetadataGenerationRunsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all metadata generation runs. Metadata generation runs represent automated processes that leverage AI/ML capabilities to create or enhance asset metadata at scale. This feature helps organizations maintain comprehensive and consistent metadata across large numbers of assets without manual intervention. It can automatically generate business descriptions, tags, and other metadata elements, significantly reducing the time and effort required for metadata management while improving consistency and completeness. Prerequisites: Valid domain identifier. User must have access to metadata generation runs in the domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata_generation_runs.with_raw_response.list_metadata_generation_runs("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMetadataGenerationRunsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMetadataGenerationRunsErrorBody
```

**Async**

```python
result = await async_client.metadata_generation_runs.with_raw_response.list_metadata_generation_runs(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListMetadataGenerationRunsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListMetadataGenerationRunsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain where you want to list metadata generation runs. |
| <code>status</code> | <code>[StatusListMetadataGenerationRunsOrStr](amazon_datazone/models/enums/status_list_metadata_generation_runs.py) \| None</code> | The status of the metadata generation runs.<br>**Default**: <code>None</code> |
| <code>type_</code> | <code>[TypeVariantVipskwOrStr](amazon_datazone/models/enums/type_variant_vipskw.py) \| None</code> | The type of the metadata generation runs.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of metadata generation runs is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of metadata generation runs, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListMetadataGenerationRuns to list the next set of revisions.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of metadata generation runs to return in a single call to ListMetadataGenerationRuns. When the number of metadata generation runs to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListMetadataGenerationRuns to list the next set of revisions.<br>**Default**: <code>None</code> |
| <code>target_identifier</code> | <code>str \| None</code> | The target ID for which you want to list metadata generation runs.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListMetadataGenerationRunsOutput](amazon_datazone/models/list_metadata_generation_runs_output.py), [ListMetadataGenerationRunsErrorBody](amazon_datazone/errors/list_metadata_generation_runs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListMetadataGenerationRunsOutput](amazon_datazone/models/list_metadata_generation_runs_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListMetadataGenerationRunsErrorBody](amazon_datazone/errors/list_metadata_generation_runs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_metadata_generation_run(domain_identifier: str, *, body: V2DomainsMetadataGenerationRunsRequest | V2DomainsMetadataGenerationRunsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartMetadataGenerationRunOutput, StartMetadataGenerationRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts the metadata generation run. Prerequisites: Asset must be created and belong to the specified domain and project. Asset type must be supported for metadata generation (e.g., Amazon Web Services Glue table). Asset must have a structured schema with valid rows and columns. Valid values for --type: BUSINESS_DESCRIPTIONS, BUSINESS_NAMES, BUSINESS_GLOSSARY_ASSOCIATIONS. The user must have permission to run metadata generation in the domain/project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.metadata_generation_runs.with_raw_response.start_metadata_generation_run("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartMetadataGenerationRunOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMetadataGenerationRunErrorBody
```

**Async**

```python
result = await async_client.metadata_generation_runs.with_raw_response.start_metadata_generation_run(
    "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartMetadataGenerationRunOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartMetadataGenerationRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain where you want to start a metadata generation run. |
| <code>body</code> | <code>[V2DomainsMetadataGenerationRunsRequest](amazon_datazone/models/v2_domains_metadata_generation_runs_request.py) \| [V2DomainsMetadataGenerationRunsRequestDict](amazon_datazone/models/v2_domains_metadata_generation_runs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[StartMetadataGenerationRunOutput](amazon_datazone/models/start_metadata_generation_run_output.py), [StartMetadataGenerationRunErrorBody](amazon_datazone/errors/start_metadata_generation_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartMetadataGenerationRunOutput](amazon_datazone/models/start_metadata_generation_run_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartMetadataGenerationRunErrorBody](amazon_datazone/errors/start_metadata_generation_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## NotebookRuns

> Source: [NotebookRuns](amazon_datazone/apis/notebook_runs.py)

<details>
<summary><code>def get_notebook_run(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetNotebookRunOutput, GetNotebookRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the details of a notebook run in Amazon SageMaker Unified Studio.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notebook_runs.with_raw_response.get_notebook_run("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNotebookRunOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNotebookRunErrorBody
```

**Async**

```python
result = await async_client.notebook_runs.with_raw_response.get_notebook_run(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNotebookRunOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNotebookRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run exists. |
| <code>identifier</code> | <code>str</code> | The identifier of the notebook run. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetNotebookRunOutput](amazon_datazone/models/get_notebook_run_output.py), [GetNotebookRunErrorBody](amazon_datazone/errors/get_notebook_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetNotebookRunOutput](amazon_datazone/models/get_notebook_run_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetNotebookRunErrorBody](amazon_datazone/errors/get_notebook_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_notebook_runs(domain_identifier: str, owning_project_identifier: str, *, notebook_identifier: str | None = None, status: StatusListNotebookRunsOrStr | None = None, schedule_identifier: str | None = None, max_results: int | None = None, sort_order: SortOrderOrStr | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListNotebookRunsOutput, ListNotebookRunsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists notebook runs in Amazon SageMaker Unified Studio.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notebook_runs.with_raw_response.list_notebook_runs("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListNotebookRunsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListNotebookRunsErrorBody
```

**Async**

```python
result = await async_client.notebook_runs.with_raw_response.list_notebook_runs(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListNotebookRunsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListNotebookRunsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon SageMaker Unified Studio domain in which to list notebook runs. |
| <code>owning_project_identifier</code> | <code>str</code> | The identifier of the project that owns the notebook runs. |
| <code>notebook_identifier</code> | <code>str \| None</code> | The identifier of the notebook to filter runs by.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusListNotebookRunsOrStr](amazon_datazone/models/enums/status_list_notebook_runs.py) \| None</code> | The status to filter notebook runs by.<br>**Default**: <code>None</code> |
| <code>schedule_identifier</code> | <code>str \| None</code> | The identifier of the schedule to filter notebook runs by.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of notebook runs to return in a single call. When the number of notebook runs exceeds the value of MaxResults, the response contains a NextToken value.<br>**Default**: <code>None</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](amazon_datazone/models/enums/sort_order.py) \| None</code> | The sort order for the results.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of notebook runs is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of notebook runs, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListNotebookRuns to list the next set of notebook runs.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListNotebookRunsOutput](amazon_datazone/models/list_notebook_runs_output.py), [ListNotebookRunsErrorBody](amazon_datazone/errors/list_notebook_runs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListNotebookRunsOutput](amazon_datazone/models/list_notebook_runs_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListNotebookRunsErrorBody](amazon_datazone/errors/list_notebook_runs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_notebook_run(domain_identifier: str, *, body: V2DomainsNotebookRunsRequest | V2DomainsNotebookRunsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartNotebookRunOutput, StartNotebookRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a notebook run in Amazon SageMaker Unified Studio. A notebook run represents the execution of an Amazon SageMaker notebook within a project. You can configure compute, network, timeout, and environment settings for the run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notebook_runs.with_raw_response.start_notebook_run("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartNotebookRunOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartNotebookRunErrorBody
```

**Async**

```python
result = await async_client.notebook_runs.with_raw_response.start_notebook_run("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartNotebookRunOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartNotebookRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run is started. |
| <code>body</code> | <code>[V2DomainsNotebookRunsRequest](amazon_datazone/models/v2_domains_notebook_runs_request.py) \| [V2DomainsNotebookRunsRequestDict](amazon_datazone/models/v2_domains_notebook_runs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[StartNotebookRunOutput](amazon_datazone/models/start_notebook_run_output.py), [StartNotebookRunErrorBody](amazon_datazone/errors/start_notebook_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartNotebookRunOutput](amazon_datazone/models/start_notebook_run_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartNotebookRunErrorBody](amazon_datazone/errors/start_notebook_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Notebooks

> Source: [Notebooks](amazon_datazone/apis/notebooks.py)

<details>
<summary><code>def create_notebook(domain_identifier: str, *, body: V2DomainsNotebooksRequest | V2DomainsNotebooksRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateNotebookOutput, CreateNotebookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a notebook in Amazon SageMaker Unified Studio. A notebook is a collaborative document within a project that contains code cells for interactive computing.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notebooks.with_raw_response.create_notebook("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateNotebookOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateNotebookErrorBody
```

**Async**

```python
result = await async_client.notebooks.with_raw_response.create_notebook("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateNotebookOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateNotebookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon SageMaker Unified Studio domain in which to create the notebook. |
| <code>body</code> | <code>[V2DomainsNotebooksRequest](amazon_datazone/models/v2_domains_notebooks_request.py) \| [V2DomainsNotebooksRequestDict](amazon_datazone/models/v2_domains_notebooks_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateNotebookOutput](amazon_datazone/models/create_notebook_output.py), [CreateNotebookErrorBody](amazon_datazone/errors/create_notebook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateNotebookOutput](amazon_datazone/models/create_notebook_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateNotebookErrorBody](amazon_datazone/errors/create_notebook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_notebook(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteNotebookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a notebook in Amazon SageMaker Unified Studio.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notebooks.with_raw_response.delete_notebook("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNotebookErrorBody
```

**Async**

```python
result = await async_client.notebooks.with_raw_response.delete_notebook("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteNotebookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon SageMaker Unified Studio domain in which the notebook exists. |
| <code>identifier</code> | <code>str</code> | The identifier of the notebook to delete. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteNotebookErrorBody](amazon_datazone/errors/delete_notebook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteNotebookErrorBody](amazon_datazone/errors/delete_notebook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_notebook(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetNotebookOutput, GetNotebookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the details of a notebook in Amazon SageMaker Unified Studio.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notebooks.with_raw_response.get_notebook("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNotebookOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNotebookErrorBody
```

**Async**

```python
result = await async_client.notebooks.with_raw_response.get_notebook("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNotebookOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNotebookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon SageMaker Unified Studio domain in which the notebook exists. |
| <code>identifier</code> | <code>str</code> | The identifier of the notebook. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetNotebookOutput](amazon_datazone/models/get_notebook_output.py), [GetNotebookErrorBody](amazon_datazone/errors/get_notebook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetNotebookOutput](amazon_datazone/models/get_notebook_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetNotebookErrorBody](amazon_datazone/errors/get_notebook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_notebooks(domain_identifier: str, owning_project_identifier: str, *, max_results: int | None = None, sort_order: SortOrderOrStr | None = None, sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None, status: StatusListNotebooksOrStr | None = None, type_: TypeListNotebooksOrStr | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListNotebooksOutput, ListNotebooksErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists notebooks in Amazon SageMaker Unified Studio.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notebooks.with_raw_response.list_notebooks("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListNotebooksOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListNotebooksErrorBody
```

**Async**

```python
result = await async_client.notebooks.with_raw_response.list_notebooks("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListNotebooksOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListNotebooksErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon SageMaker Unified Studio domain in which to list notebooks. |
| <code>owning_project_identifier</code> | <code>str</code> | The identifier of the project that owns the notebooks. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of notebooks to return in a single call. When the number of notebooks exceeds the value of MaxResults, the response contains a NextToken value.<br>**Default**: <code>None</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](amazon_datazone/models/enums/sort_order.py) \| None</code> | The sort order for the results.<br>**Default**: <code>None</code> |
| <code>sort_by</code> | <code>[SortByAmazonDataZoneNotebooksApiOrStr](amazon_datazone/models/enums/sort_by_amazon_data_zone_notebooks_api.py) \| None</code> | The field to sort the results by.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusListNotebooksOrStr](amazon_datazone/models/enums/status_list_notebooks.py) \| None</code> | The status to filter notebooks by.<br>**Default**: <code>None</code> |
| <code>type_</code> | <code>[TypeListNotebooksOrStr](amazon_datazone/models/enums/type_list_notebooks.py) \| None</code> | The type to filter notebooks by.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of notebooks is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of notebooks, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListNotebooks to list the next set of notebooks.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListNotebooksOutput](amazon_datazone/models/list_notebooks_output.py), [ListNotebooksErrorBody](amazon_datazone/errors/list_notebooks_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListNotebooksOutput](amazon_datazone/models/list_notebooks_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListNotebooksErrorBody](amazon_datazone/errors/list_notebooks_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_notebook(domain_identifier: str, identifier: str, *, body: V2DomainsNotebooksRequestUpdateNotebook | V2DomainsNotebooksRequestUpdateNotebookDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateNotebookOutput, UpdateNotebookErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a notebook in Amazon SageMaker Unified Studio.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.notebooks.with_raw_response.update_notebook("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateNotebookOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNotebookErrorBody
```

**Async**

```python
result = await async_client.notebooks.with_raw_response.update_notebook("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateNotebookOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateNotebookErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon SageMaker Unified Studio domain in which the notebook exists. |
| <code>identifier</code> | <code>str</code> | The identifier of the notebook to update. |
| <code>body</code> | <code>[V2DomainsNotebooksRequestUpdateNotebook](amazon_datazone/models/v2_domains_notebooks_request_update_notebook.py) \| [V2DomainsNotebooksRequestUpdateNotebookDict](amazon_datazone/models/v2_domains_notebooks_request_update_notebook.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateNotebookOutput](amazon_datazone/models/update_notebook_output.py), [UpdateNotebookErrorBody](amazon_datazone/errors/update_notebook_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateNotebookOutput](amazon_datazone/models/update_notebook_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateNotebookErrorBody](amazon_datazone/errors/update_notebook_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Operations

> Source: [Operations](amazon_datazone/apis/operations.py)

<details>
<summary><code>def accept_predictions(domain_identifier: str, identifier: str, *, revision: str | None = None, body: V2DomainsAssetsAcceptPredictionsRequest | V2DomainsAssetsAcceptPredictionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AcceptPredictionsOutput, AcceptPredictionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts automatically generated business-friendly metadata for your Amazon DataZone assets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.accept_predictions("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AcceptPredictionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptPredictionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.accept_predictions(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AcceptPredictionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptPredictionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain. |
| <code>identifier</code> | <code>str</code> | The identifier of the asset. |
| <code>revision</code> | <code>str \| None</code> | The revision that is to be made to the asset.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2DomainsAssetsAcceptPredictionsRequest](amazon_datazone/models/v2_domains_assets_accept_predictions_request.py) \| [V2DomainsAssetsAcceptPredictionsRequestDict](amazon_datazone/models/v2_domains_assets_accept_predictions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[AcceptPredictionsOutput](amazon_datazone/models/accept_predictions_output.py), [AcceptPredictionsErrorBody](amazon_datazone/errors/accept_predictions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AcceptPredictionsOutput](amazon_datazone/models/accept_predictions_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[AcceptPredictionsErrorBody](amazon_datazone/errors/accept_predictions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def accept_subscription_request(domain_identifier: str, identifier: str, *, body: V2DomainsSubscriptionRequestsAcceptRequest | V2DomainsSubscriptionRequestsAcceptRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AcceptSubscriptionRequestOutput, AcceptSubscriptionRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Accepts a subscription request to a specific asset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.accept_subscription_request("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AcceptSubscriptionRequestOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptSubscriptionRequestErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.accept_subscription_request(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AcceptSubscriptionRequestOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AcceptSubscriptionRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The Amazon DataZone domain where the specified subscription request is being accepted. |
| <code>identifier</code> | <code>str</code> | The unique identifier of the subscription request that is to be accepted. |
| <code>body</code> | <code>[V2DomainsSubscriptionRequestsAcceptRequest](amazon_datazone/models/v2_domains_subscription_requests_accept_request.py) \| [V2DomainsSubscriptionRequestsAcceptRequestDict](amazon_datazone/models/v2_domains_subscription_requests_accept_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[AcceptSubscriptionRequestOutput](amazon_datazone/models/accept_subscription_request_output.py), [AcceptSubscriptionRequestErrorBody](amazon_datazone/errors/accept_subscription_request_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AcceptSubscriptionRequestOutput](amazon_datazone/models/accept_subscription_request_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[AcceptSubscriptionRequestErrorBody](amazon_datazone/errors/accept_subscription_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def add_entity_owner(domain_identifier: str, entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr, entity_identifier: str, *, body: V2DomainsEntitiesEntityIdentifierAddOwnerRequest | V2DomainsEntitiesEntityIdentifierAddOwnerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AddEntityOwnerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds the owner of an entity (a domain unit).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.add_entity_owner(
    "some example string", EntityTypeAmazonDataZoneOperationsApi.DOMAIN_UNIT, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddEntityOwnerErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.add_entity_owner(
    "some example string", EntityTypeAmazonDataZoneOperationsApi.DOMAIN_UNIT, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddEntityOwnerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain in which you want to add the entity owner. |
| <code>entity_type</code> | <code>[EntityTypeAmazonDataZoneOperationsApiOrStr](amazon_datazone/models/enums/entity_type_amazon_data_zone_operations_api.py)</code> | The type of an entity. |
| <code>entity_identifier</code> | <code>str</code> | The ID of the entity to which you want to add an owner. |
| <code>body</code> | <code>[V2DomainsEntitiesEntityIdentifierAddOwnerRequest](amazon_datazone/models/v2_domains_entities_entity_identifier_add_owner_request.py) \| [V2DomainsEntitiesEntityIdentifierAddOwnerRequestDict](amazon_datazone/models/v2_domains_entities_entity_identifier_add_owner_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [AddEntityOwnerErrorBody](amazon_datazone/errors/add_entity_owner_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[AddEntityOwnerErrorBody](amazon_datazone/errors/add_entity_owner_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def add_policy_grant(domain_identifier: str, entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr, entity_identifier: str, *, body: V2DomainsPoliciesManagedEntityIdentifierAddGrantRequest | V2DomainsPoliciesManagedEntityIdentifierAddGrantRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[AddPolicyGrantOutput, AddPolicyGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Adds a policy grant (an authorization policy) to a specified entity, including domain units, environment blueprint configurations, or environment profiles.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.add_policy_grant(
    "some example string", EntityTypeEnvironmentblueprintconfiguration.DOMAIN_UNIT, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AddPolicyGrantOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddPolicyGrantErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.add_policy_grant(
    "some example string", EntityTypeEnvironmentblueprintconfiguration.DOMAIN_UNIT, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type AddPolicyGrantOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AddPolicyGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to add a policy grant. |
| <code>entity_type</code> | <code>[EntityTypeEnvironmentblueprintconfigurationOrStr](amazon_datazone/models/enums/entity_type_environmentblueprintconfiguration.py)</code> | The type of entity (resource) to which the grant is added. |
| <code>entity_identifier</code> | <code>str</code> | The ID of the entity (resource) to which you want to add a policy grant. |
| <code>body</code> | <code>[V2DomainsPoliciesManagedEntityIdentifierAddGrantRequest](amazon_datazone/models/v2_domains_policies_managed_entity_identifier_add_grant_request.py) \| [V2DomainsPoliciesManagedEntityIdentifierAddGrantRequestDict](amazon_datazone/models/v2_domains_policies_managed_entity_identifier_add_grant_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[AddPolicyGrantOutput](amazon_datazone/models/add_policy_grant_output.py), [AddPolicyGrantErrorBody](amazon_datazone/errors/add_policy_grant_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[AddPolicyGrantOutput](amazon_datazone/models/add_policy_grant_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[AddPolicyGrantErrorBody](amazon_datazone/errors/add_policy_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_environment_role(domain_identifier: str, environment_identifier: str, environment_role_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AssociateEnvironmentRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates the environment role in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.associate_environment_role(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateEnvironmentRoleErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.associate_environment_role(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateEnvironmentRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the environment role is associated. |
| <code>environment_identifier</code> | <code>str</code> | The ID of the Amazon DataZone environment. |
| <code>environment_role_arn</code> | <code>str</code> | The ARN of the environment role. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [AssociateEnvironmentRoleErrorBody](amazon_datazone/errors/associate_environment_role_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[AssociateEnvironmentRoleErrorBody](amazon_datazone/errors/associate_environment_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def associate_governed_terms(domain_identifier: str, entity_identifier: str, entity_type: EntityTypeAssetOrStr, *, body: V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequest | V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], AssociateGovernedTermsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Associates governed terms with an asset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.associate_governed_terms(
    "some example string", "some example string", EntityTypeAsset.ASSET
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateGovernedTermsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.associate_governed_terms(
    "some example string", "some example string", EntityTypeAsset.ASSET
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type AssociateGovernedTermsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where governed terms are to be associated with an asset. |
| <code>entity_identifier</code> | <code>str</code> | The ID of the asset with which you want to associate a governed term. |
| <code>entity_type</code> | <code>[EntityTypeAssetOrStr](amazon_datazone/models/enums/entity_type_asset.py)</code> | The type of the asset with which you want to associate a governed term. |
| <code>body</code> | <code>[V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequest](amazon_datazone/models/v2_domains_entities_entity_identifier_associate_governed_terms_request.py) \| [V2DomainsEntitiesEntityIdentifierAssociateGovernedTermsRequestDict](amazon_datazone/models/v2_domains_entities_entity_identifier_associate_governed_terms_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [AssociateGovernedTermsErrorBody](amazon_datazone/errors/associate_governed_terms_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[AssociateGovernedTermsErrorBody](amazon_datazone/errors/associate_governed_terms_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_get_attributes_metadata(domain_identifier: str, entity_type: EntityTypeAssetListingOrStr, entity_identifier: str, attribute_identifier: list[str], *, entity_revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchGetAttributesMetadataOutput, BatchGetAttributesMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the attribute metadata.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_get_attributes_metadata(
    "some example string", EntityTypeAssetListing.ASSET, "some example string", ["some example string"]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetAttributesMetadataOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetAttributesMetadataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_get_attributes_metadata(
    "some example string", EntityTypeAssetListing.ASSET, "some example string", ["some example string"]
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchGetAttributesMetadataOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchGetAttributesMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The domain ID where you want to get the attribute metadata. |
| <code>entity_type</code> | <code>[EntityTypeAssetListingOrStr](amazon_datazone/models/enums/entity_type_asset_listing.py)</code> | The entity type for which you want to get attribute metadata. |
| <code>entity_identifier</code> | <code>str</code> | The entity ID for which you want to get attribute metadata. |
| <code>attribute_identifier</code> | <code>list&#91;str&#93;</code> | The attribute identifier. |
| <code>entity_revision</code> | <code>str \| None</code> | The entity revision for which you want to get attribute metadata.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[BatchGetAttributesMetadataOutput](amazon_datazone/models/batch_get_attributes_metadata_output.py), [BatchGetAttributesMetadataErrorBody](amazon_datazone/errors/batch_get_attributes_metadata_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchGetAttributesMetadataOutput](amazon_datazone/models/batch_get_attributes_metadata_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchGetAttributesMetadataErrorBody](amazon_datazone/errors/batch_get_attributes_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def batch_put_attributes_metadata(domain_identifier: str, entity_type: EntityTypeAssetListingOrStr, entity_identifier: str, *, body: V2DomainsEntitiesEntityIdentifierAttributesMetadataRequest | V2DomainsEntitiesEntityIdentifierAttributesMetadataRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[BatchPutAttributesMetadataOutput, BatchPutAttributesMetadataErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Writes the attribute metadata.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.batch_put_attributes_metadata(
    "some example string", EntityTypeAssetListing.ASSET, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchPutAttributesMetadataOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchPutAttributesMetadataErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.batch_put_attributes_metadata(
    "some example string", EntityTypeAssetListing.ASSET, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type BatchPutAttributesMetadataOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type BatchPutAttributesMetadataErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The domain ID where you want to write the attribute metadata. |
| <code>entity_type</code> | <code>[EntityTypeAssetListingOrStr](amazon_datazone/models/enums/entity_type_asset_listing.py)</code> | The entity type for which you want to write the attribute metadata. |
| <code>entity_identifier</code> | <code>str</code> | The entity ID for which you want to write the attribute metadata. |
| <code>body</code> | <code>[V2DomainsEntitiesEntityIdentifierAttributesMetadataRequest](amazon_datazone/models/v2_domains_entities_entity_identifier_attributes_metadata_request.py) \| [V2DomainsEntitiesEntityIdentifierAttributesMetadataRequestDict](amazon_datazone/models/v2_domains_entities_entity_identifier_attributes_metadata_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[BatchPutAttributesMetadataOutput](amazon_datazone/models/batch_put_attributes_metadata_output.py), [BatchPutAttributesMetadataErrorBody](amazon_datazone/errors/batch_put_attributes_metadata_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[BatchPutAttributesMetadataOutput](amazon_datazone/models/batch_put_attributes_metadata_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[BatchPutAttributesMetadataErrorBody](amazon_datazone/errors/batch_put_attributes_metadata_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_metadata_generation_run(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CancelMetadataGenerationRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels the metadata generation run. Prerequisites: The run must exist and be in a cancelable status (e.g., SUBMITTED, IN_PROGRESS). Runs in SUCCEEDED status cannot be cancelled. User must have access to the run and cancel permissions.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.cancel_metadata_generation_run(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelMetadataGenerationRunErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.cancel_metadata_generation_run(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelMetadataGenerationRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the metadata generation run is to be cancelled. |
| <code>identifier</code> | <code>str</code> | The ID of the metadata generation run. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [CancelMetadataGenerationRunErrorBody](amazon_datazone/errors/cancel_metadata_generation_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[CancelMetadataGenerationRunErrorBody](amazon_datazone/errors/cancel_metadata_generation_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def cancel_subscription(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CancelSubscriptionOutput, CancelSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Cancels the subscription to the specified asset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.cancel_subscription("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelSubscriptionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelSubscriptionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.cancel_subscription(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CancelSubscriptionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CancelSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The unique identifier of the Amazon DataZone domain where the subscription request is being cancelled. |
| <code>identifier</code> | <code>str</code> | The unique identifier of the subscription that is being cancelled. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CancelSubscriptionOutput](amazon_datazone/models/cancel_subscription_output.py), [CancelSubscriptionErrorBody](amazon_datazone/errors/cancel_subscription_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CancelSubscriptionOutput](amazon_datazone/models/cancel_subscription_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CancelSubscriptionErrorBody](amazon_datazone/errors/cancel_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_project_membership(domain_identifier: str, project_identifier: str, *, body: V2DomainsProjectsCreateMembershipRequest | V2DomainsProjectsCreateMembershipRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], CreateProjectMembershipErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a project membership in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.create_project_membership("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProjectMembershipErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.create_project_membership(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProjectMembershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which project membership is created. |
| <code>project_identifier</code> | <code>str</code> | The ID of the project for which this project membership was created. |
| <code>body</code> | <code>[V2DomainsProjectsCreateMembershipRequest](amazon_datazone/models/v2_domains_projects_create_membership_request.py) \| [V2DomainsProjectsCreateMembershipRequestDict](amazon_datazone/models/v2_domains_projects_create_membership_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [CreateProjectMembershipErrorBody](amazon_datazone/errors/create_project_membership_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[CreateProjectMembershipErrorBody](amazon_datazone/errors/create_project_membership_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_project_membership(domain_identifier: str, project_identifier: str, *, body: V2DomainsProjectsDeleteMembershipRequest | V2DomainsProjectsDeleteMembershipRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteProjectMembershipErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes project membership in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.delete_project_membership("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProjectMembershipErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.delete_project_membership(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProjectMembershipErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain where project membership is deleted. |
| <code>project_identifier</code> | <code>str</code> | The ID of the Amazon DataZone project the membership to which is deleted. |
| <code>body</code> | <code>[V2DomainsProjectsDeleteMembershipRequest](amazon_datazone/models/v2_domains_projects_delete_membership_request.py) \| [V2DomainsProjectsDeleteMembershipRequestDict](amazon_datazone/models/v2_domains_projects_delete_membership_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteProjectMembershipErrorBody](amazon_datazone/errors/delete_project_membership_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteProjectMembershipErrorBody](amazon_datazone/errors/delete_project_membership_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_environment_role(domain_identifier: str, environment_identifier: str, environment_role_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisassociateEnvironmentRoleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates the environment role in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disassociate_environment_role(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateEnvironmentRoleErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disassociate_environment_role(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateEnvironmentRoleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which an environment role is disassociated. |
| <code>environment_identifier</code> | <code>str</code> | The ID of the environment. |
| <code>environment_role_arn</code> | <code>str</code> | The ARN of the environment role. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DisassociateEnvironmentRoleErrorBody](amazon_datazone/errors/disassociate_environment_role_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateEnvironmentRoleErrorBody](amazon_datazone/errors/disassociate_environment_role_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def disassociate_governed_terms(domain_identifier: str, entity_identifier: str, entity_type: EntityTypeAssetOrStr, *, body: V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequest | V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DisassociateGovernedTermsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Disassociates restricted terms from an asset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.disassociate_governed_terms(
    "some example string", "some example string", EntityTypeAsset.ASSET
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateGovernedTermsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.disassociate_governed_terms(
    "some example string", "some example string", EntityTypeAsset.ASSET
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DisassociateGovernedTermsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to disassociate restricted terms from an asset. |
| <code>entity_identifier</code> | <code>str</code> | The ID of an asset from which you want to disassociate restricted terms. |
| <code>entity_type</code> | <code>[EntityTypeAssetOrStr](amazon_datazone/models/enums/entity_type_asset.py)</code> | The type of the asset from which you want to disassociate restricted terms. |
| <code>body</code> | <code>[V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequest](amazon_datazone/models/v2_domains_entities_entity_identifier_disassociate_governed_terms_request.py) \| [V2DomainsEntitiesEntityIdentifierDisassociateGovernedTermsRequestDict](amazon_datazone/models/v2_domains_entities_entity_identifier_disassociate_governed_terms_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DisassociateGovernedTermsErrorBody](amazon_datazone/errors/disassociate_governed_terms_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DisassociateGovernedTermsErrorBody](amazon_datazone/errors/disassociate_governed_terms_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_data_source_run(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetDataSourceRunOutput, GetDataSourceRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets an Amazon DataZone data source run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_data_source_run("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataSourceRunOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataSourceRunErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_data_source_run(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetDataSourceRunOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetDataSourceRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain in which this data source run was performed. |
| <code>identifier</code> | <code>str</code> | The ID of the data source run. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetDataSourceRunOutput](amazon_datazone/models/get_data_source_run_output.py), [GetDataSourceRunErrorBody](amazon_datazone/errors/get_data_source_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetDataSourceRunOutput](amazon_datazone/models/get_data_source_run_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetDataSourceRunErrorBody](amazon_datazone/errors/get_data_source_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_environment_credentials(domain_identifier: str, environment_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetEnvironmentCredentialsOutput, GetEnvironmentCredentialsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the credentials of an environment in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_environment_credentials("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEnvironmentCredentialsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnvironmentCredentialsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_environment_credentials(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetEnvironmentCredentialsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetEnvironmentCredentialsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which this environment and its credentials exist. |
| <code>environment_identifier</code> | <code>str</code> | The ID of the environment whose credentials this operation gets. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetEnvironmentCredentialsOutput](amazon_datazone/models/get_environment_credentials_output.py), [GetEnvironmentCredentialsErrorBody](amazon_datazone/errors/get_environment_credentials_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetEnvironmentCredentialsOutput](amazon_datazone/models/get_environment_credentials_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetEnvironmentCredentialsErrorBody](amazon_datazone/errors/get_environment_credentials_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_iam_portal_login_url(domain_identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetIamPortalLoginUrlOutput, GetIamPortalLoginUrlErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the data portal URL for the specified Amazon DataZone domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_iam_portal_login_url("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIamPortalLoginUrlOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIamPortalLoginUrlErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_iam_portal_login_url("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetIamPortalLoginUrlOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetIamPortalLoginUrlErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | the ID of the Amazon DataZone domain the data portal of which you want to get. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetIamPortalLoginUrlOutput](amazon_datazone/models/get_iam_portal_login_url_output.py), [GetIamPortalLoginUrlErrorBody](amazon_datazone/errors/get_iam_portal_login_url_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetIamPortalLoginUrlOutput](amazon_datazone/models/get_iam_portal_login_url_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetIamPortalLoginUrlErrorBody](amazon_datazone/errors/get_iam_portal_login_url_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_job_run(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetJobRunOutput, GetJobRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The details of the job run.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_job_run("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetJobRunOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobRunErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_job_run("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetJobRunOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetJobRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain. |
| <code>identifier</code> | <code>str</code> | The ID of the job run. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetJobRunOutput](amazon_datazone/models/get_job_run_output.py), [GetJobRunErrorBody](amazon_datazone/errors/get_job_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetJobRunOutput](amazon_datazone/models/get_job_run_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetJobRunErrorBody](amazon_datazone/errors/get_job_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_notebook_export(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetNotebookExportOutput, GetNotebookExportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the details of a notebook export in Amazon SageMaker Unified Studio.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.get_notebook_export("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNotebookExportOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNotebookExportErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.get_notebook_export(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetNotebookExportOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetNotebookExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon SageMaker Unified Studio domain in which the notebook export exists. |
| <code>identifier</code> | <code>str</code> | The identifier of the notebook export. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetNotebookExportOutput](amazon_datazone/models/get_notebook_export_output.py), [GetNotebookExportErrorBody](amazon_datazone/errors/get_notebook_export_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetNotebookExportOutput](amazon_datazone/models/get_notebook_export_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetNotebookExportErrorBody](amazon_datazone/errors/get_notebook_export_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_accounts_in_account_pool(domain_identifier: str, identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAccountsInAccountPoolOutput, ListAccountsInAccountPoolErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the accounts in the specified account pool.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_accounts_in_account_pool("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAccountsInAccountPoolOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccountsInAccountPoolErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_accounts_in_account_pool(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAccountsInAccountPoolOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAccountsInAccountPoolErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain in which the accounts in the specified account pool are to be listed. |
| <code>identifier</code> | <code>str</code> | The ID of the account pool whose accounts are to be listed. |
| <code>next_token</code> | <code>str \| None</code> | When the number of accounts is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of accounts, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListAccountsInAccountPool to list the next set of accounts.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of accounts to return in a single call to ListAccountsInAccountPool. When the number of accounts to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListAccountsInAccountPool to list the next set of accounts.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListAccountsInAccountPoolOutput](amazon_datazone/models/list_accounts_in_account_pool_output.py), [ListAccountsInAccountPoolErrorBody](amazon_datazone/errors/list_accounts_in_account_pool_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAccountsInAccountPoolOutput](amazon_datazone/models/list_accounts_in_account_pool_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAccountsInAccountPoolErrorBody](amazon_datazone/errors/list_accounts_in_account_pool_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_data_source_run_activities(domain_identifier: str, identifier: str, *, status: StatusListDataSourceRunActivitiesOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDataSourceRunActivitiesOutput, ListDataSourceRunActivitiesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists data source run activities.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_data_source_run_activities(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSourceRunActivitiesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSourceRunActivitiesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_data_source_run_activities(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSourceRunActivitiesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSourceRunActivitiesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which to list data source run activities. |
| <code>identifier</code> | <code>str</code> | The identifier of the data source run. |
| <code>status</code> | <code>[StatusListDataSourceRunActivitiesOrStr](amazon_datazone/models/enums/status_list_data_source_run_activities.py) \| None</code> | The status of the data source run.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of activities is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of activities, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListDataSourceRunActivities to list the next set of activities.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of activities to return in a single call to ListDataSourceRunActivities. When the number of activities to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListDataSourceRunActivities to list the next set of activities.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListDataSourceRunActivitiesOutput](amazon_datazone/models/list_data_source_run_activities_output.py), [ListDataSourceRunActivitiesErrorBody](amazon_datazone/errors/list_data_source_run_activities_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDataSourceRunActivitiesOutput](amazon_datazone/models/list_data_source_run_activities_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDataSourceRunActivitiesErrorBody](amazon_datazone/errors/list_data_source_run_activities_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_entity_owners(domain_identifier: str, entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr, entity_identifier: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListEntityOwnersOutput, ListEntityOwnersErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the entity (domain units) owners.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_entity_owners(
    "some example string", EntityTypeAmazonDataZoneOperationsApi.DOMAIN_UNIT, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEntityOwnersOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEntityOwnersErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_entity_owners(
    "some example string", EntityTypeAmazonDataZoneOperationsApi.DOMAIN_UNIT, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListEntityOwnersOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListEntityOwnersErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to list entity owners. |
| <code>entity_type</code> | <code>[EntityTypeAmazonDataZoneOperationsApiOrStr](amazon_datazone/models/enums/entity_type_amazon_data_zone_operations_api.py)</code> | The type of the entity that you want to list. |
| <code>entity_identifier</code> | <code>str</code> | The ID of the entity that you want to list. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of entities to return in a single call to ListEntityOwners. When the number of entities to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListEntityOwners to list the next set of entities.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of entities is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of entities, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListEntityOwners to list the next set of entities.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListEntityOwnersOutput](amazon_datazone/models/list_entity_owners_output.py), [ListEntityOwnersErrorBody](amazon_datazone/errors/list_entity_owners_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListEntityOwnersOutput](amazon_datazone/models/list_entity_owners_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListEntityOwnersErrorBody](amazon_datazone/errors/list_entity_owners_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_lineage_node_history(domain_identifier: str, identifier: str, *, max_results: int | None = None, next_token: str | None = None, direction: DirectionOrStr | None = None, timestamp_gte: str | None = None, timestamp_lte: str | None = None, sort_order: SortOrderOrStr | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListLineageNodeHistoryOutput, ListLineageNodeHistoryErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the history of the specified data lineage node.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_lineage_node_history("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLineageNodeHistoryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLineageNodeHistoryErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_lineage_node_history(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListLineageNodeHistoryOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListLineageNodeHistoryErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to list the history of the specified data lineage node. |
| <code>identifier</code> | <code>str</code> | The ID of the data lineage node whose history you want to list. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of history items to return in a single call to ListLineageNodeHistory. When the number of memberships to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListLineageNodeHistory to list the next set of items.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of history items is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of items, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListLineageNodeHistory to list the next set of items.<br>**Default**: <code>None</code> |
| <code>direction</code> | <code>[DirectionOrStr](amazon_datazone/models/enums/direction.py) \| None</code> | The direction of the data lineage node refers to the lineage node having neighbors in that direction. For example, if direction is UPSTREAM, the ListLineageNodeHistory API responds with historical versions with upstream neighbors only.<br>**Default**: <code>None</code> |
| <code>timestamp_gte</code> | <code>str \| None</code> | Specifies whether the action is to return data lineage node history from the time after the event timestamp.<br>**Default**: <code>None</code> |
| <code>timestamp_lte</code> | <code>str \| None</code> | Specifies whether the action is to return data lineage node history from the time prior of the event timestamp.<br>**Default**: <code>None</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](amazon_datazone/models/enums/sort_order.py) \| None</code> | The order by which you want data lineage node history to be sorted.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListLineageNodeHistoryOutput](amazon_datazone/models/list_lineage_node_history_output.py), [ListLineageNodeHistoryErrorBody](amazon_datazone/errors/list_lineage_node_history_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListLineageNodeHistoryOutput](amazon_datazone/models/list_lineage_node_history_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListLineageNodeHistoryErrorBody](amazon_datazone/errors/list_lineage_node_history_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_notifications(domain_identifier: str, type_: TypeListNotificationsOrStr, *, after_timestamp: str | None = None, before_timestamp: str | None = None, subjects: list[str] | None = None, task_status: TaskStatusOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListNotificationsOutput, ListNotificationsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all Amazon DataZone notifications.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_notifications("some example string", TypeListNotifications.TASK)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListNotificationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListNotificationsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_notifications(
    "some example string", TypeListNotifications.TASK
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListNotificationsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListNotificationsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain. |
| <code>type_</code> | <code>[TypeListNotificationsOrStr](amazon_datazone/models/enums/type_list_notifications.py)</code> | The type of notifications. |
| <code>after_timestamp</code> | <code>str \| None</code> | The time after which you want to list notifications.<br>**Default**: <code>None</code> |
| <code>before_timestamp</code> | <code>str \| None</code> | The time before which you want to list notifications.<br>**Default**: <code>None</code> |
| <code>subjects</code> | <code>list&#91;str&#93; \| None</code> | The subjects of notifications.<br>**Default**: <code>None</code> |
| <code>task_status</code> | <code>[TaskStatusOrStr](amazon_datazone/models/enums/task_status.py) \| None</code> | The task status of notifications.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of notifications to return in a single call to ListNotifications. When the number of notifications to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListNotifications to list the next set of notifications.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of notifications is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of notifications, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListNotifications to list the next set of notifications.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListNotificationsOutput](amazon_datazone/models/list_notifications_output.py), [ListNotificationsErrorBody](amazon_datazone/errors/list_notifications_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListNotificationsOutput](amazon_datazone/models/list_notifications_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListNotificationsErrorBody](amazon_datazone/errors/list_notifications_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_policy_grants(domain_identifier: str, entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr, entity_identifier: str, policy_type: PolicyTypeListPolicyGrantsOrStr, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListPolicyGrantsOutput, ListPolicyGrantsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists policy grants.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_policy_grants(
    "some example string",
    EntityTypeEnvironmentblueprintconfiguration.DOMAIN_UNIT,
    "some example string",
    PolicyTypeListPolicyGrants.CREATE_DOMAIN_UNIT,
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPolicyGrantsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPolicyGrantsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_policy_grants(
    "some example string",
    EntityTypeEnvironmentblueprintconfiguration.DOMAIN_UNIT,
    "some example string",
    PolicyTypeListPolicyGrants.CREATE_DOMAIN_UNIT,
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListPolicyGrantsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListPolicyGrantsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to list policy grants. |
| <code>entity_type</code> | <code>[EntityTypeEnvironmentblueprintconfigurationOrStr](amazon_datazone/models/enums/entity_type_environmentblueprintconfiguration.py)</code> | The type of entity for which you want to list policy grants. |
| <code>entity_identifier</code> | <code>str</code> | The ID of the entity for which you want to list policy grants. |
| <code>policy_type</code> | <code>[PolicyTypeListPolicyGrantsOrStr](amazon_datazone/models/enums/policy_type_list_policy_grants.py)</code> | The type of policy that you want to list. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of grants to return in a single call to ListPolicyGrants. When the number of grants to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListPolicyGrants to list the next set of grants.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of grants is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of grants, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListPolicyGrants to list the next set of grants.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListPolicyGrantsOutput](amazon_datazone/models/list_policy_grants_output.py), [ListPolicyGrantsErrorBody](amazon_datazone/errors/list_policy_grants_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListPolicyGrantsOutput](amazon_datazone/models/list_policy_grants_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListPolicyGrantsErrorBody](amazon_datazone/errors/list_policy_grants_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_project_memberships(domain_identifier: str, project_identifier: str, *, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListProjectMembershipsOutput, ListProjectMembershipsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists all members of the specified project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_project_memberships("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProjectMembershipsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProjectMembershipsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_project_memberships(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProjectMembershipsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProjectMembershipsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which you want to list project memberships. |
| <code>project_identifier</code> | <code>str</code> | The identifier of the project whose memberships you want to list. |
| <code>sort_by</code> | <code>[SortByOrStr](amazon_datazone/models/enums/sort_by.py) \| None</code> | The method by which you want to sort the project memberships.<br>**Default**: <code>None</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](amazon_datazone/models/enums/sort_order.py) \| None</code> | The sort order of the project memberships.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of memberships is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of memberships, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListProjectMemberships to list the next set of memberships.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of memberships to return in a single call to ListProjectMemberships. When the number of memberships to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListProjectMemberships to list the next set of memberships.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListProjectMembershipsOutput](amazon_datazone/models/list_project_memberships_output.py), [ListProjectMembershipsErrorBody](amazon_datazone/errors/list_project_memberships_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListProjectMembershipsOutput](amazon_datazone/models/list_project_memberships_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListProjectMembershipsErrorBody](amazon_datazone/errors/list_project_memberships_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_rules(domain_identifier: str, target_type: TargetTypeListRulesOrStr, target_identifier: str, *, rule_type: RuleTypeListRulesOrStr | None = None, rule_action: RuleActionOrStr | None = None, project_ids: list[str] | None = None, asset_types: list[str] | None = None, data_product: bool | None = None, include_cascaded: bool | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListRulesOutput, ListRulesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists existing rules. In Amazon DataZone, a rule is a formal agreement that enforces specific requirements across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance standards in data management processes. For instance, a metadata enforcement rule can specify the required information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment with organizational standards.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.list_rules(
    "some example string", TargetTypeListRules.DOMAIN_UNIT, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRulesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRulesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.list_rules(
    "some example string", TargetTypeListRules.DOMAIN_UNIT, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListRulesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListRulesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain in which the rules are to be listed. |
| <code>target_type</code> | <code>[TargetTypeListRulesOrStr](amazon_datazone/models/enums/target_type_list_rules.py)</code> | The target type of the rule. |
| <code>target_identifier</code> | <code>str</code> | The target ID of the rule. |
| <code>rule_type</code> | <code>[RuleTypeListRulesOrStr](amazon_datazone/models/enums/rule_type_list_rules.py) \| None</code> | The type of the rule.<br>**Default**: <code>None</code> |
| <code>rule_action</code> | <code>[RuleActionOrStr](amazon_datazone/models/enums/rule_action.py) \| None</code> | The action of the rule.<br>**Default**: <code>None</code> |
| <code>project_ids</code> | <code>list&#91;str&#93; \| None</code> | The IDs of projects in which rules are to be listed.<br>**Default**: <code>None</code> |
| <code>asset_types</code> | <code>list&#91;str&#93; \| None</code> | The asset types of the rule.<br>**Default**: <code>None</code> |
| <code>data_product</code> | <code>bool \| None</code> | The data product of the rule.<br>**Default**: <code>None</code> |
| <code>include_cascaded</code> | <code>bool \| None</code> | Specifies whether to include cascading rules in the results.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of rules to return in a single call to ListRules. When the number of rules to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListRules to list the next set of rules.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of rules is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of rules, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListRules to list the next set of rules.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListRulesOutput](amazon_datazone/models/list_rules_output.py), [ListRulesErrorBody](amazon_datazone/errors/list_rules_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListRulesOutput](amazon_datazone/models/list_rules_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListRulesErrorBody](amazon_datazone/errors/list_rules_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def query_graph(domain_identifier: str, *, max_results: int | None = None, next_token: str | None = None, body: V2DomainsGraphQueryRequest | V2DomainsGraphQueryRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[QueryGraphOutput, QueryGraphErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Queries entities in the graph store.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.query_graph("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type QueryGraphOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type QueryGraphErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.query_graph("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type QueryGraphOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type QueryGraphErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of entities to return in a single call to QueryGraph. When the number of entities to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to QueryGraph to list the next set of entities.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of entities is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of entities, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to QueryGraph to list the next set of entities.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2DomainsGraphQueryRequest](amazon_datazone/models/v2_domains_graph_query_request.py) \| [V2DomainsGraphQueryRequestDict](amazon_datazone/models/v2_domains_graph_query_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[QueryGraphOutput](amazon_datazone/models/query_graph_output.py), [QueryGraphErrorBody](amazon_datazone/errors/query_graph_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[QueryGraphOutput](amazon_datazone/models/query_graph_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[QueryGraphErrorBody](amazon_datazone/errors/query_graph_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reject_predictions(domain_identifier: str, identifier: str, *, revision: str | None = None, body: V2DomainsAssetsRejectPredictionsRequest | V2DomainsAssetsRejectPredictionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RejectPredictionsOutput, RejectPredictionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Rejects automatically generated business-friendly metadata for your Amazon DataZone assets.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reject_predictions("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RejectPredictionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectPredictionsErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reject_predictions(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RejectPredictionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectPredictionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain. |
| <code>identifier</code> | <code>str</code> | The identifier of the prediction. |
| <code>revision</code> | <code>str \| None</code> | The revision that is to be made to the asset.<br>**Default**: <code>None</code> |
| <code>body</code> | <code>[V2DomainsAssetsRejectPredictionsRequest](amazon_datazone/models/v2_domains_assets_reject_predictions_request.py) \| [V2DomainsAssetsRejectPredictionsRequestDict](amazon_datazone/models/v2_domains_assets_reject_predictions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[RejectPredictionsOutput](amazon_datazone/models/reject_predictions_output.py), [RejectPredictionsErrorBody](amazon_datazone/errors/reject_predictions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RejectPredictionsOutput](amazon_datazone/models/reject_predictions_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[RejectPredictionsErrorBody](amazon_datazone/errors/reject_predictions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def reject_subscription_request(domain_identifier: str, identifier: str, *, body: V2DomainsSubscriptionRequestsRejectRequest | V2DomainsSubscriptionRequestsRejectRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RejectSubscriptionRequestOutput, RejectSubscriptionRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Rejects the specified subscription request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.reject_subscription_request("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RejectSubscriptionRequestOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectSubscriptionRequestErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.reject_subscription_request(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RejectSubscriptionRequestOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RejectSubscriptionRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which the subscription request was rejected. |
| <code>identifier</code> | <code>str</code> | The identifier of the subscription request that was rejected. |
| <code>body</code> | <code>[V2DomainsSubscriptionRequestsRejectRequest](amazon_datazone/models/v2_domains_subscription_requests_reject_request.py) \| [V2DomainsSubscriptionRequestsRejectRequestDict](amazon_datazone/models/v2_domains_subscription_requests_reject_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[RejectSubscriptionRequestOutput](amazon_datazone/models/reject_subscription_request_output.py), [RejectSubscriptionRequestErrorBody](amazon_datazone/errors/reject_subscription_request_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RejectSubscriptionRequestOutput](amazon_datazone/models/reject_subscription_request_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[RejectSubscriptionRequestErrorBody](amazon_datazone/errors/reject_subscription_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_entity_owner(domain_identifier: str, entity_type: EntityTypeAmazonDataZoneOperationsApiOrStr, entity_identifier: str, *, body: V2DomainsEntitiesEntityIdentifierRemoveOwnerRequest | V2DomainsEntitiesEntityIdentifierRemoveOwnerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RemoveEntityOwnerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes an owner from an entity.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.remove_entity_owner(
    "some example string", EntityTypeAmazonDataZoneOperationsApi.DOMAIN_UNIT, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveEntityOwnerErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.remove_entity_owner(
    "some example string", EntityTypeAmazonDataZoneOperationsApi.DOMAIN_UNIT, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemoveEntityOwnerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to remove an owner from an entity. |
| <code>entity_type</code> | <code>[EntityTypeAmazonDataZoneOperationsApiOrStr](amazon_datazone/models/enums/entity_type_amazon_data_zone_operations_api.py)</code> | The type of the entity from which you want to remove an owner. |
| <code>entity_identifier</code> | <code>str</code> | The ID of the entity from which you want to remove an owner. |
| <code>body</code> | <code>[V2DomainsEntitiesEntityIdentifierRemoveOwnerRequest](amazon_datazone/models/v2_domains_entities_entity_identifier_remove_owner_request.py) \| [V2DomainsEntitiesEntityIdentifierRemoveOwnerRequestDict](amazon_datazone/models/v2_domains_entities_entity_identifier_remove_owner_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [RemoveEntityOwnerErrorBody](amazon_datazone/errors/remove_entity_owner_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[RemoveEntityOwnerErrorBody](amazon_datazone/errors/remove_entity_owner_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def remove_policy_grant(domain_identifier: str, entity_type: EntityTypeEnvironmentblueprintconfigurationOrStr, entity_identifier: str, *, body: V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequest | V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], RemovePolicyGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Removes a policy grant.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.remove_policy_grant(
    "some example string", EntityTypeEnvironmentblueprintconfiguration.DOMAIN_UNIT, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemovePolicyGrantErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.remove_policy_grant(
    "some example string", EntityTypeEnvironmentblueprintconfiguration.DOMAIN_UNIT, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RemovePolicyGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to remove a policy grant. |
| <code>entity_type</code> | <code>[EntityTypeEnvironmentblueprintconfigurationOrStr](amazon_datazone/models/enums/entity_type_environmentblueprintconfiguration.py)</code> | The type of the entity from which you want to remove a policy grant. |
| <code>entity_identifier</code> | <code>str</code> | The ID of the entity from which you want to remove a policy grant. |
| <code>body</code> | <code>[V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequest](amazon_datazone/models/v2_domains_policies_managed_entity_identifier_remove_grant_request.py) \| [V2DomainsPoliciesManagedEntityIdentifierRemoveGrantRequestDict](amazon_datazone/models/v2_domains_policies_managed_entity_identifier_remove_grant_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [RemovePolicyGrantErrorBody](amazon_datazone/errors/remove_policy_grant_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[RemovePolicyGrantErrorBody](amazon_datazone/errors/remove_policy_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def revoke_subscription(domain_identifier: str, identifier: str, *, body: V2DomainsSubscriptionsRevokeRequest | V2DomainsSubscriptionsRevokeRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[RevokeSubscriptionOutput, RevokeSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Revokes a specified subscription in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.revoke_subscription("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RevokeSubscriptionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeSubscriptionErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.revoke_subscription(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type RevokeSubscriptionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type RevokeSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain where you want to revoke a subscription. |
| <code>identifier</code> | <code>str</code> | The identifier of the revoked subscription. |
| <code>body</code> | <code>[V2DomainsSubscriptionsRevokeRequest](amazon_datazone/models/v2_domains_subscriptions_revoke_request.py) \| [V2DomainsSubscriptionsRevokeRequestDict](amazon_datazone/models/v2_domains_subscriptions_revoke_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[RevokeSubscriptionOutput](amazon_datazone/models/revoke_subscription_output.py), [RevokeSubscriptionErrorBody](amazon_datazone/errors/revoke_subscription_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[RevokeSubscriptionOutput](amazon_datazone/models/revoke_subscription_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[RevokeSubscriptionErrorBody](amazon_datazone/errors/revoke_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search(domain_identifier: str, *, body: V2DomainsSearchRequest | V2DomainsSearchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchOutput, SearchErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Searches for assets in Amazon DataZone. Search in Amazon DataZone is a powerful capability that enables users to discover and explore data assets, glossary terms, and data products across their organization. It provides both basic and advanced search functionality, allowing users to find resources based on names, descriptions, metadata, and other attributes. Search can be scoped to specific types of resources (like assets, glossary terms, or data products) and can be filtered using various criteria such as creation date, owner, or status. The search functionality is essential for making the wealth of data resources in an organization discoverable and usable, helping users find the right data for their needs quickly and efficiently. Many search commands in Amazon DataZone are paginated, including search and search-types. When the result set is large, Amazon DataZone returns a nextToken in the response. This token can be used to retrieve the next page of results. Prerequisites: The --domain-identifier must refer to an existing Amazon DataZone domain. --search-scope must be one of: ASSET, GLOSSARY_TERM, DATA_PRODUCT, or GLOSSARY. The user must have search permissions in the specified

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.search("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.search("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain. |
| <code>body</code> | <code>[V2DomainsSearchRequest](amazon_datazone/models/v2_domains_search_request.py) \| [V2DomainsSearchRequestDict](amazon_datazone/models/v2_domains_search_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[SearchOutput](amazon_datazone/models/search_output.py), [SearchErrorBody](amazon_datazone/errors/search_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchOutput](amazon_datazone/models/search_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchErrorBody](amazon_datazone/errors/search_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_group_profiles(domain_identifier: str, *, body: V2DomainsSearchGroupProfilesRequest | V2DomainsSearchGroupProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchGroupProfilesOutput, SearchGroupProfilesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Searches group profiles in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.search_group_profiles("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchGroupProfilesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchGroupProfilesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.search_group_profiles("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchGroupProfilesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchGroupProfilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which you want to search group profiles. |
| <code>body</code> | <code>[V2DomainsSearchGroupProfilesRequest](amazon_datazone/models/v2_domains_search_group_profiles_request.py) \| [V2DomainsSearchGroupProfilesRequestDict](amazon_datazone/models/v2_domains_search_group_profiles_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[SearchGroupProfilesOutput](amazon_datazone/models/search_group_profiles_output.py), [SearchGroupProfilesErrorBody](amazon_datazone/errors/search_group_profiles_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchGroupProfilesOutput](amazon_datazone/models/search_group_profiles_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchGroupProfilesErrorBody](amazon_datazone/errors/search_group_profiles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_types(domain_identifier: str, *, body: V2DomainsTypesSearchRequest | V2DomainsTypesSearchRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchTypesOutput, SearchTypesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Searches for types in Amazon DataZone. Prerequisites: The --domain-identifier must refer to an existing Amazon DataZone domain. --search-scope must be one of the valid values including: ASSET_TYPE, GLOSSARY_TERM_TYPE, DATA_PRODUCT_TYPE. The --managed flag must be present without a value. The user must have permissions for form or asset types in the domain. If using --filters, ensure that the JSON is valid. Filters contain correct structure (attribute, value, operator).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.search_types("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchTypesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchTypesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.search_types("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchTypesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchTypesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which to invoke the SearchTypes action. |
| <code>body</code> | <code>[V2DomainsTypesSearchRequest](amazon_datazone/models/v2_domains_types_search_request.py) \| [V2DomainsTypesSearchRequestDict](amazon_datazone/models/v2_domains_types_search_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[SearchTypesOutput](amazon_datazone/models/search_types_output.py), [SearchTypesErrorBody](amazon_datazone/errors/search_types_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchTypesOutput](amazon_datazone/models/search_types_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchTypesErrorBody](amazon_datazone/errors/search_types_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def search_user_profiles(domain_identifier: str, *, body: V2DomainsSearchUserProfilesRequest | V2DomainsSearchUserProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[SearchUserProfilesOutput, SearchUserProfilesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Searches user profiles in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.search_user_profiles("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchUserProfilesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchUserProfilesErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.search_user_profiles("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type SearchUserProfilesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type SearchUserProfilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which you want to search user profiles. |
| <code>body</code> | <code>[V2DomainsSearchUserProfilesRequest](amazon_datazone/models/v2_domains_search_user_profiles_request.py) \| [V2DomainsSearchUserProfilesRequestDict](amazon_datazone/models/v2_domains_search_user_profiles_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[SearchUserProfilesOutput](amazon_datazone/models/search_user_profiles_output.py), [SearchUserProfilesErrorBody](amazon_datazone/errors/search_user_profiles_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[SearchUserProfilesOutput](amazon_datazone/models/search_user_profiles_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[SearchUserProfilesErrorBody](amazon_datazone/errors/search_user_profiles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_notebook_export(domain_identifier: str, *, body: V2DomainsNotebookExportsRequest | V2DomainsNotebookExportsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartNotebookExportOutput, StartNotebookExportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a notebook export in Amazon SageMaker Unified Studio. This operation exports a notebook to a specified file format and stores the output in Amazon Simple Storage Service.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_notebook_export("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartNotebookExportOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartNotebookExportErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_notebook_export("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartNotebookExportOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartNotebookExportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon SageMaker Unified Studio domain in which to export the notebook. |
| <code>body</code> | <code>[V2DomainsNotebookExportsRequest](amazon_datazone/models/v2_domains_notebook_exports_request.py) \| [V2DomainsNotebookExportsRequestDict](amazon_datazone/models/v2_domains_notebook_exports_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[StartNotebookExportOutput](amazon_datazone/models/start_notebook_export_output.py), [StartNotebookExportErrorBody](amazon_datazone/errors/start_notebook_export_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartNotebookExportOutput](amazon_datazone/models/start_notebook_export_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartNotebookExportErrorBody](amazon_datazone/errors/start_notebook_export_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_notebook_import(domain_identifier: str, *, body: V2DomainsNotebookImportsRequest | V2DomainsNotebookImportsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartNotebookImportOutput, StartNotebookImportErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a notebook import in Amazon SageMaker Unified Studio. This operation imports a notebook from an Amazon Simple Storage Service location into a project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_notebook_import("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartNotebookImportOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartNotebookImportErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_notebook_import("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartNotebookImportOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartNotebookImportErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon SageMaker Unified Studio domain in which to import the notebook. |
| <code>body</code> | <code>[V2DomainsNotebookImportsRequest](amazon_datazone/models/v2_domains_notebook_imports_request.py) \| [V2DomainsNotebookImportsRequestDict](amazon_datazone/models/v2_domains_notebook_imports_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[StartNotebookImportOutput](amazon_datazone/models/start_notebook_import_output.py), [StartNotebookImportErrorBody](amazon_datazone/errors/start_notebook_import_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartNotebookImportOutput](amazon_datazone/models/start_notebook_import_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartNotebookImportErrorBody](amazon_datazone/errors/start_notebook_import_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_notebook_sync(domain_identifier: str, *, body: V2DomainsNotebookSyncsRequest | V2DomainsNotebookSyncsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartNotebookSyncOutput, StartNotebookSyncErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Starts a notebook sync in Amazon SageMaker Unified Studio. This operation syncs a notebook from a Git repository into a project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.start_notebook_sync("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartNotebookSyncOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartNotebookSyncErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.start_notebook_sync("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartNotebookSyncOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartNotebookSyncErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon SageMaker Unified Studio domain in which to sync the notebook. |
| <code>body</code> | <code>[V2DomainsNotebookSyncsRequest](amazon_datazone/models/v2_domains_notebook_syncs_request.py) \| [V2DomainsNotebookSyncsRequestDict](amazon_datazone/models/v2_domains_notebook_syncs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[StartNotebookSyncOutput](amazon_datazone/models/start_notebook_sync_output.py), [StartNotebookSyncErrorBody](amazon_datazone/errors/start_notebook_sync_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartNotebookSyncOutput](amazon_datazone/models/start_notebook_sync_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartNotebookSyncErrorBody](amazon_datazone/errors/start_notebook_sync_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def stop_notebook_run(domain_identifier: str, identifier: str, *, body: V2DomainsNotebookRunsStopRequest | V2DomainsNotebookRunsStopRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StopNotebookRunOutput, StopNotebookRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Stops a running notebook run in Amazon SageMaker Unified Studio.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.stop_notebook_run("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopNotebookRunOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopNotebookRunErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.stop_notebook_run("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StopNotebookRunOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StopNotebookRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon SageMaker Unified Studio domain in which the notebook run is stopped. |
| <code>identifier</code> | <code>str</code> | The identifier of the notebook run to stop. |
| <code>body</code> | <code>[V2DomainsNotebookRunsStopRequest](amazon_datazone/models/v2_domains_notebook_runs_stop_request.py) \| [V2DomainsNotebookRunsStopRequestDict](amazon_datazone/models/v2_domains_notebook_runs_stop_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[StopNotebookRunOutput](amazon_datazone/models/stop_notebook_run_output.py), [StopNotebookRunErrorBody](amazon_datazone/errors/stop_notebook_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StopNotebookRunOutput](amazon_datazone/models/stop_notebook_run_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StopNotebookRunErrorBody](amazon_datazone/errors/stop_notebook_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_root_domain_unit_owner(domain_identifier: str, *, body: V2DomainsRootDomainUnitOwnerRequest | V2DomainsRootDomainUnitOwnerRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UpdateRootDomainUnitOwnerErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the owner of the root domain unit.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_root_domain_unit_owner("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRootDomainUnitOwnerErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_root_domain_unit_owner("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRootDomainUnitOwnerErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where the root domain unit owner is to be updated. |
| <code>body</code> | <code>[V2DomainsRootDomainUnitOwnerRequest](amazon_datazone/models/v2_domains_root_domain_unit_owner_request.py) \| [V2DomainsRootDomainUnitOwnerRequestDict](amazon_datazone/models/v2_domains_root_domain_unit_owner_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [UpdateRootDomainUnitOwnerErrorBody](amazon_datazone/errors/update_root_domain_unit_owner_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRootDomainUnitOwnerErrorBody](amazon_datazone/errors/update_root_domain_unit_owner_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_subscription_grant_status(domain_identifier: str, identifier: str, asset_identifier: str, *, body: V2DomainsSubscriptionGrantsStatusAssetIdentifierRequest | V2DomainsSubscriptionGrantsStatusAssetIdentifierRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateSubscriptionGrantStatusOutput, UpdateSubscriptionGrantStatusErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the status of the specified subscription grant status in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.operations.with_raw_response.update_subscription_grant_status(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateSubscriptionGrantStatusOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubscriptionGrantStatusErrorBody
```

**Async**

```python
result = await async_client.operations.with_raw_response.update_subscription_grant_status(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateSubscriptionGrantStatusOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubscriptionGrantStatusErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which a subscription grant status is to be updated. |
| <code>identifier</code> | <code>str</code> | The identifier of the subscription grant the status of which is to be updated. |
| <code>asset_identifier</code> | <code>str</code> | The identifier of the asset the subscription grant status of which is to be updated. |
| <code>body</code> | <code>[V2DomainsSubscriptionGrantsStatusAssetIdentifierRequest](amazon_datazone/models/v2_domains_subscription_grants_status_asset_identifier_request.py) \| [V2DomainsSubscriptionGrantsStatusAssetIdentifierRequestDict](amazon_datazone/models/v2_domains_subscription_grants_status_asset_identifier_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateSubscriptionGrantStatusOutput](amazon_datazone/models/update_subscription_grant_status_output.py), [UpdateSubscriptionGrantStatusErrorBody](amazon_datazone/errors/update_subscription_grant_status_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateSubscriptionGrantStatusOutput](amazon_datazone/models/update_subscription_grant_status_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateSubscriptionGrantStatusErrorBody](amazon_datazone/errors/update_subscription_grant_status_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## ProjectProfiles

> Source: [ProjectProfiles](amazon_datazone/apis/project_profiles.py)

<details>
<summary><code>def create_project_profile(domain_identifier: str, *, body: V2DomainsProjectProfilesRequest | V2DomainsProjectProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateProjectProfileOutput, CreateProjectProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a project profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.project_profiles.with_raw_response.create_project_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProjectProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProjectProfileErrorBody
```

**Async**

```python
result = await async_client.project_profiles.with_raw_response.create_project_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProjectProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProjectProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | A domain ID of the project profile. |
| <code>body</code> | <code>[V2DomainsProjectProfilesRequest](amazon_datazone/models/v2_domains_project_profiles_request.py) \| [V2DomainsProjectProfilesRequestDict](amazon_datazone/models/v2_domains_project_profiles_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateProjectProfileOutput](amazon_datazone/models/create_project_profile_output.py), [CreateProjectProfileErrorBody](amazon_datazone/errors/create_project_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateProjectProfileOutput](amazon_datazone/models/create_project_profile_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateProjectProfileErrorBody](amazon_datazone/errors/create_project_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_project_profile(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteProjectProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a project profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.project_profiles.with_raw_response.delete_project_profile("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProjectProfileErrorBody
```

**Async**

```python
result = await async_client.project_profiles.with_raw_response.delete_project_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProjectProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where a project profile is deleted. |
| <code>identifier</code> | <code>str</code> | The ID of the project profile that is deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteProjectProfileErrorBody](amazon_datazone/errors/delete_project_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteProjectProfileErrorBody](amazon_datazone/errors/delete_project_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_project_profile(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetProjectProfileOutput, GetProjectProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

The details of the project profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.project_profiles.with_raw_response.get_project_profile("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetProjectProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProjectProfileErrorBody
```

**Async**

```python
result = await async_client.project_profiles.with_raw_response.get_project_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetProjectProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProjectProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain. |
| <code>identifier</code> | <code>str</code> | The ID of the project profile. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetProjectProfileOutput](amazon_datazone/models/get_project_profile_output.py), [GetProjectProfileErrorBody](amazon_datazone/errors/get_project_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetProjectProfileOutput](amazon_datazone/models/get_project_profile_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetProjectProfileErrorBody](amazon_datazone/errors/get_project_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_project_profiles(domain_identifier: str, *, name: str | None = None, sort_by: SortByOrStr | None = None, sort_order: SortOrderOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListProjectProfilesOutput, ListProjectProfilesErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists project profiles.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.project_profiles.with_raw_response.list_project_profiles("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProjectProfilesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProjectProfilesErrorBody
```

**Async**

```python
result = await async_client.project_profiles.with_raw_response.list_project_profiles("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProjectProfilesOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProjectProfilesErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to list project profiles. |
| <code>name</code> | <code>str \| None</code> | The name of a project profile.<br>**Default**: <code>None</code> |
| <code>sort_by</code> | <code>[SortByOrStr](amazon_datazone/models/enums/sort_by.py) \| None</code> | Specifies by what to sort project profiles.<br>**Default**: <code>None</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](amazon_datazone/models/enums/sort_order.py) \| None</code> | Specifies the sort order of the project profiles.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of project profiles is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of project profiles, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListProjectProfiles to list the next set of project profiles.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of project profiles to return in a single call to ListProjectProfiles. When the number of project profiles to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListProjectProfiles to list the next set of project profiles.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListProjectProfilesOutput](amazon_datazone/models/list_project_profiles_output.py), [ListProjectProfilesErrorBody](amazon_datazone/errors/list_project_profiles_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListProjectProfilesOutput](amazon_datazone/models/list_project_profiles_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListProjectProfilesErrorBody](amazon_datazone/errors/list_project_profiles_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_project_profile(domain_identifier: str, identifier: str, *, body: V2DomainsProjectProfilesRequestUpdateProjectProfile | V2DomainsProjectProfilesRequestUpdateProjectProfileDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateProjectProfileOutput, UpdateProjectProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a project profile.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.project_profiles.with_raw_response.update_project_profile("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateProjectProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProjectProfileErrorBody
```

**Async**

```python
result = await async_client.project_profiles.with_raw_response.update_project_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateProjectProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProjectProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where a project profile is to be updated. |
| <code>identifier</code> | <code>str</code> | The ID of a project profile that is to be updated. |
| <code>body</code> | <code>[V2DomainsProjectProfilesRequestUpdateProjectProfile](amazon_datazone/models/v2_domains_project_profiles_request_update_project_profile.py) \| [V2DomainsProjectProfilesRequestUpdateProjectProfileDict](amazon_datazone/models/v2_domains_project_profiles_request_update_project_profile.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateProjectProfileOutput](amazon_datazone/models/update_project_profile_output.py), [UpdateProjectProfileErrorBody](amazon_datazone/errors/update_project_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateProjectProfileOutput](amazon_datazone/models/update_project_profile_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateProjectProfileErrorBody](amazon_datazone/errors/update_project_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Projects

> Source: [Projects](amazon_datazone/apis/projects.py)

<details>
<summary><code>def create_project(domain_identifier: str, *, body: V2DomainsProjectsRequest | V2DomainsProjectsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateProjectOutput, CreateProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates an Amazon DataZone project.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.projects.with_raw_response.create_project("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProjectOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProjectErrorBody
```

**Async**

```python
result = await async_client.projects.with_raw_response.create_project("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateProjectOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which this project is created. |
| <code>body</code> | <code>[V2DomainsProjectsRequest](amazon_datazone/models/v2_domains_projects_request.py) \| [V2DomainsProjectsRequestDict](amazon_datazone/models/v2_domains_projects_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateProjectOutput](amazon_datazone/models/create_project_output.py), [CreateProjectErrorBody](amazon_datazone/errors/create_project_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateProjectOutput](amazon_datazone/models/create_project_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateProjectErrorBody](amazon_datazone/errors/create_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_project(domain_identifier: str, identifier: str, *, skip_deletion_check: bool | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a project in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.projects.with_raw_response.delete_project("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProjectErrorBody
```

**Async**

```python
result = await async_client.projects.with_raw_response.delete_project("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the project is deleted. |
| <code>identifier</code> | <code>str</code> | The identifier of the project that is to be deleted. |
| <code>skip_deletion_check</code> | <code>bool \| None</code> | Specifies the optional flag to delete all child entities within the project.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteProjectErrorBody](amazon_datazone/errors/delete_project_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteProjectErrorBody](amazon_datazone/errors/delete_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_project(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetProjectOutput, GetProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a project in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.projects.with_raw_response.get_project("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetProjectOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProjectErrorBody
```

**Async**

```python
result = await async_client.projects.with_raw_response.get_project("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetProjectOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the project exists. |
| <code>identifier</code> | <code>str</code> | The ID of the project. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetProjectOutput](amazon_datazone/models/get_project_output.py), [GetProjectErrorBody](amazon_datazone/errors/get_project_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetProjectOutput](amazon_datazone/models/get_project_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetProjectErrorBody](amazon_datazone/errors/get_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_projects(domain_identifier: str, *, user_identifier: str | None = None, group_identifier: str | None = None, name: str | None = None, project_category: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListProjectsOutput, ListProjectsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists Amazon DataZone projects.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.projects.with_raw_response.list_projects("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProjectsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProjectsErrorBody
```

**Async**

```python
result = await async_client.projects.with_raw_response.list_projects("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListProjectsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListProjectsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain. |
| <code>user_identifier</code> | <code>str \| None</code> | The identifier of the Amazon DataZone user.<br>**Default**: <code>None</code> |
| <code>group_identifier</code> | <code>str \| None</code> | The identifier of a group.<br>**Default**: <code>None</code> |
| <code>name</code> | <code>str \| None</code> | The name of the project.<br>**Default**: <code>None</code> |
| <code>project_category</code> | <code>str \| None</code> | A parameter to filter projects by their category.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of projects is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of projects, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListProjects to list the next set of projects.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of projects to return in a single call to ListProjects. When the number of projects to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListProjects to list the next set of projects.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListProjectsOutput](amazon_datazone/models/list_projects_output.py), [ListProjectsErrorBody](amazon_datazone/errors/list_projects_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListProjectsOutput](amazon_datazone/models/list_projects_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListProjectsErrorBody](amazon_datazone/errors/list_projects_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_project(domain_identifier: str, identifier: str, *, body: V2DomainsProjectsRequestUpdateProject | V2DomainsProjectsRequestUpdateProjectDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateProjectOutput, UpdateProjectErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified project in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.projects.with_raw_response.update_project("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateProjectOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProjectErrorBody
```

**Async**

```python
result = await async_client.projects.with_raw_response.update_project("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateProjectOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateProjectErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain where a project is being updated. |
| <code>identifier</code> | <code>str</code> | The identifier of the project that is to be updated. |
| <code>body</code> | <code>[V2DomainsProjectsRequestUpdateProject](amazon_datazone/models/v2_domains_projects_request_update_project.py) \| [V2DomainsProjectsRequestUpdateProjectDict](amazon_datazone/models/v2_domains_projects_request_update_project.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateProjectOutput](amazon_datazone/models/update_project_output.py), [UpdateProjectErrorBody](amazon_datazone/errors/update_project_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateProjectOutput](amazon_datazone/models/update_project_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateProjectErrorBody](amazon_datazone/errors/update_project_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Revisions

> Source: [Revisions](amazon_datazone/apis/revisions.py)

<details>
<summary><code>def create_asset_revision(domain_identifier: str, identifier: str, *, body: V2DomainsAssetsRevisionsRequest | V2DomainsAssetsRevisionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateAssetRevisionOutput, CreateAssetRevisionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a revision of the asset. Asset revisions represent new versions of existing assets, capturing changes to either the underlying data or its metadata. They maintain a historical record of how assets evolve over time, who made changes, and when those changes occurred. This versioning capability is crucial for governance and compliance, allowing organizations to track changes, understand their impact, and roll back if necessary. Prerequisites: Asset must already exist in the domain with identifier. formsInput is required when asset has the form type. typeRevision should be the latest version of form type. The form content must include all required fields (e.g., bucketArn for S3ObjectCollectionForm). The owning project of the original asset must still exist and be active. User must have write access to the project and domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.revisions.with_raw_response.create_asset_revision("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAssetRevisionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAssetRevisionErrorBody
```

**Async**

```python
result = await async_client.revisions.with_raw_response.create_asset_revision(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateAssetRevisionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateAssetRevisionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The unique identifier of the domain where the asset is being revised. |
| <code>identifier</code> | <code>str</code> | The identifier of the asset. |
| <code>body</code> | <code>[V2DomainsAssetsRevisionsRequest](amazon_datazone/models/v2_domains_assets_revisions_request.py) \| [V2DomainsAssetsRevisionsRequestDict](amazon_datazone/models/v2_domains_assets_revisions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateAssetRevisionOutput](amazon_datazone/models/create_asset_revision_output.py), [CreateAssetRevisionErrorBody](amazon_datazone/errors/create_asset_revision_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateAssetRevisionOutput](amazon_datazone/models/create_asset_revision_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateAssetRevisionErrorBody](amazon_datazone/errors/create_asset_revision_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def create_data_product_revision(domain_identifier: str, identifier: str, *, body: V2DomainsDataProductsRevisionsRequest | V2DomainsDataProductsRevisionsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateDataProductRevisionOutput, CreateDataProductRevisionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a data product revision. Prerequisites: The original data product must exist in the given domain. User must have permissions on the data product. The domain must be valid and accessible. The new revision name must comply with naming constraints (if required).

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.revisions.with_raw_response.create_data_product_revision("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDataProductRevisionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataProductRevisionErrorBody
```

**Async**

```python
result = await async_client.revisions.with_raw_response.create_data_product_revision(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateDataProductRevisionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateDataProductRevisionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where the data product revision is created. |
| <code>identifier</code> | <code>str</code> | The ID of the data product revision. |
| <code>body</code> | <code>[V2DomainsDataProductsRevisionsRequest](amazon_datazone/models/v2_domains_data_products_revisions_request.py) \| [V2DomainsDataProductsRevisionsRequestDict](amazon_datazone/models/v2_domains_data_products_revisions_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateDataProductRevisionOutput](amazon_datazone/models/create_data_product_revision_output.py), [CreateDataProductRevisionErrorBody](amazon_datazone/errors/create_data_product_revision_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateDataProductRevisionOutput](amazon_datazone/models/create_data_product_revision_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateDataProductRevisionErrorBody](amazon_datazone/errors/create_data_product_revision_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_asset_revisions(domain_identifier: str, identifier: str, *, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListAssetRevisionsOutput, ListAssetRevisionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists the revisions for the asset. Prerequisites: The asset must exist in the domain. There must be at least one revision of the asset (which happens automatically after creation). The domain must be valid and active. User must have permissions on the asset and domain.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.revisions.with_raw_response.list_asset_revisions("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAssetRevisionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssetRevisionsErrorBody
```

**Async**

```python
result = await async_client.revisions.with_raw_response.list_asset_revisions(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListAssetRevisionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListAssetRevisionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the domain. |
| <code>identifier</code> | <code>str</code> | The identifier of the asset. |
| <code>next_token</code> | <code>str \| None</code> | When the number of revisions is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of revisions, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListAssetRevisions to list the next set of revisions.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of revisions to return in a single call to ListAssetRevisions. When the number of revisions to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListAssetRevisions to list the next set of revisions.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListAssetRevisionsOutput](amazon_datazone/models/list_asset_revisions_output.py), [ListAssetRevisionsErrorBody](amazon_datazone/errors/list_asset_revisions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListAssetRevisionsOutput](amazon_datazone/models/list_asset_revisions_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListAssetRevisionsErrorBody](amazon_datazone/errors/list_asset_revisions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_data_product_revisions(domain_identifier: str, identifier: str, *, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDataProductRevisionsOutput, ListDataProductRevisionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists data product revisions. Prerequisites: The data product ID must exist within the domain. User must have view permissions on the data product. The domain must be in a valid and accessible state.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.revisions.with_raw_response.list_data_product_revisions("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataProductRevisionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataProductRevisionsErrorBody
```

**Async**

```python
result = await async_client.revisions.with_raw_response.list_data_product_revisions(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataProductRevisionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataProductRevisionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain of the data product revisions that you want to list. |
| <code>identifier</code> | <code>str</code> | The ID of the data product revision. |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of asset filters to return in a single call to ListDataProductRevisions. When the number of data product revisions to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListDataProductRevisions to list the next set of data product revisions.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of data product revisions is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of data product revisions, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListDataProductRevisions to list the next set of data product revisions.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListDataProductRevisionsOutput](amazon_datazone/models/list_data_product_revisions_output.py), [ListDataProductRevisionsErrorBody](amazon_datazone/errors/list_data_product_revisions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDataProductRevisionsOutput](amazon_datazone/models/list_data_product_revisions_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDataProductRevisionsErrorBody](amazon_datazone/errors/list_data_product_revisions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Rules

> Source: [Rules](amazon_datazone/apis/rules.py)

<details>
<summary><code>def create_rule(domain_identifier: str, *, body: V2DomainsRulesRequest | V2DomainsRulesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateRuleOutput, CreateRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a rule in Amazon DataZone. A rule is a formal agreement that enforces specific requirements across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance standards in data management processes. For instance, a metadata enforcement rule can specify the required information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment with organizational standards.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.create_rule("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.create_rule("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where the rule is created. |
| <code>body</code> | <code>[V2DomainsRulesRequest](amazon_datazone/models/v2_domains_rules_request.py) \| [V2DomainsRulesRequestDict](amazon_datazone/models/v2_domains_rules_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateRuleOutput](amazon_datazone/models/create_rule_output.py), [CreateRuleErrorBody](amazon_datazone/errors/create_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateRuleOutput](amazon_datazone/models/create_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateRuleErrorBody](amazon_datazone/errors/create_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_rule(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a rule in Amazon DataZone. A rule is a formal agreement that enforces specific requirements across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance standards in data management processes. For instance, a metadata enforcement rule can specify the required information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment with organizational standards.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.delete_rule("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.delete_rule("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain that where the rule is to be deleted. |
| <code>identifier</code> | <code>str</code> | The ID of the rule that is to be deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteRuleErrorBody](amazon_datazone/errors/delete_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteRuleErrorBody](amazon_datazone/errors/delete_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_rule(domain_identifier: str, identifier: str, *, revision: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetRuleOutput, GetRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the details of a rule in Amazon DataZone. A rule is a formal agreement that enforces specific requirements across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance standards in data management processes. For instance, a metadata enforcement rule can specify the required information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment with organizational standards.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.get_rule("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.get_rule("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where the GetRule action is to be invoked. |
| <code>identifier</code> | <code>str</code> | The ID of the rule. |
| <code>revision</code> | <code>str \| None</code> | The revision of the rule.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetRuleOutput](amazon_datazone/models/get_rule_output.py), [GetRuleErrorBody](amazon_datazone/errors/get_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetRuleOutput](amazon_datazone/models/get_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetRuleErrorBody](amazon_datazone/errors/get_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_rule(domain_identifier: str, identifier: str, *, body: V2DomainsRulesRequestUpdateRule | V2DomainsRulesRequestUpdateRuleDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateRuleOutput, UpdateRuleErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a rule. In Amazon DataZone, a rule is a formal agreement that enforces specific requirements across user workflows (e.g., publishing assets to the catalog, requesting subscriptions, creating projects) within the Amazon DataZone data portal. These rules help maintain consistency, ensure compliance, and uphold governance standards in data management processes. For instance, a metadata enforcement rule can specify the required information for creating a subscription request or publishing a data asset to the catalog, ensuring alignment with organizational standards.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.rules.with_raw_response.update_rule("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRuleErrorBody
```

**Async**

```python
result = await async_client.rules.with_raw_response.update_rule("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateRuleOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateRuleErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain in which a rule is to be updated. |
| <code>identifier</code> | <code>str</code> | The ID of the rule that is to be updated |
| <code>body</code> | <code>[V2DomainsRulesRequestUpdateRule](amazon_datazone/models/v2_domains_rules_request_update_rule.py) \| [V2DomainsRulesRequestUpdateRuleDict](amazon_datazone/models/v2_domains_rules_request_update_rule.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateRuleOutput](amazon_datazone/models/update_rule_output.py), [UpdateRuleErrorBody](amazon_datazone/errors/update_rule_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateRuleOutput](amazon_datazone/models/update_rule_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateRuleErrorBody](amazon_datazone/errors/update_rule_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Runs

> Source: [Runs](amazon_datazone/apis/runs.py)

<details>
<summary><code>def list_data_source_runs(domain_identifier: str, data_source_identifier: str, *, status: StatusListDataSourceRunsOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListDataSourceRunsOutput, ListDataSourceRunsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists data source runs in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.runs.with_raw_response.list_data_source_runs("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSourceRunsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSourceRunsErrorBody
```

**Async**

```python
result = await async_client.runs.with_raw_response.list_data_source_runs("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListDataSourceRunsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListDataSourceRunsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which to invoke the ListDataSourceRuns action. |
| <code>data_source_identifier</code> | <code>str</code> | The identifier of the data source. |
| <code>status</code> | <code>[StatusListDataSourceRunsOrStr](amazon_datazone/models/enums/status_list_data_source_runs.py) \| None</code> | The status of the data source.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of runs is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of runs, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListDataSourceRuns to list the next set of runs.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of runs to return in a single call to ListDataSourceRuns. When the number of runs to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListDataSourceRuns to list the next set of runs.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListDataSourceRunsOutput](amazon_datazone/models/list_data_source_runs_output.py), [ListDataSourceRunsErrorBody](amazon_datazone/errors/list_data_source_runs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListDataSourceRunsOutput](amazon_datazone/models/list_data_source_runs_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListDataSourceRunsErrorBody](amazon_datazone/errors/list_data_source_runs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_job_runs(domain_identifier: str, job_identifier: str, *, status: StatusListJobRunsOrStr | None = None, sort_order: SortOrderOrStr | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListJobRunsOutput, ListJobRunsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists job runs.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.runs.with_raw_response.list_job_runs("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListJobRunsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobRunsErrorBody
```

**Async**

```python
result = await async_client.runs.with_raw_response.list_job_runs("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListJobRunsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListJobRunsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the domain where you want to list job runs. |
| <code>job_identifier</code> | <code>str</code> | The ID of the job run. |
| <code>status</code> | <code>[StatusListJobRunsOrStr](amazon_datazone/models/enums/status_list_job_runs.py) \| None</code> | The status of a job run.<br>**Default**: <code>None</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](amazon_datazone/models/enums/sort_order.py) \| None</code> | Specifies the order in which job runs are to be sorted.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of job runs is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of job runs, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListJobRuns to list the next set of job runs.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of job runs to return in a single call to ListJobRuns. When the number of job runs to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListJobRuns to list the next set of job runs.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListJobRunsOutput](amazon_datazone/models/list_job_runs_output.py), [ListJobRunsErrorBody](amazon_datazone/errors/list_job_runs_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListJobRunsOutput](amazon_datazone/models/list_job_runs_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListJobRunsErrorBody](amazon_datazone/errors/list_job_runs_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def start_data_source_run(domain_identifier: str, data_source_identifier: str, *, body: V2DomainsDataSourcesRunsRequest | V2DomainsDataSourcesRunsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[StartDataSourceRunOutput, StartDataSourceRunErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Start the run of the specified data source in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.runs.with_raw_response.start_data_source_run("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDataSourceRunOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDataSourceRunErrorBody
```

**Async**

```python
result = await async_client.runs.with_raw_response.start_data_source_run("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type StartDataSourceRunOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type StartDataSourceRunErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which to start a data source run. |
| <code>data_source_identifier</code> | <code>str</code> | The identifier of the data source. |
| <code>body</code> | <code>[V2DomainsDataSourcesRunsRequest](amazon_datazone/models/v2_domains_data_sources_runs_request.py) \| [V2DomainsDataSourcesRunsRequestDict](amazon_datazone/models/v2_domains_data_sources_runs_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[StartDataSourceRunOutput](amazon_datazone/models/start_data_source_run_output.py), [StartDataSourceRunErrorBody](amazon_datazone/errors/start_data_source_run_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[StartDataSourceRunOutput](amazon_datazone/models/start_data_source_run_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[StartDataSourceRunErrorBody](amazon_datazone/errors/start_data_source_run_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SubscriptionGrants

> Source: [SubscriptionGrants](amazon_datazone/apis/subscription_grants.py)

<details>
<summary><code>def create_subscription_grant(domain_identifier: str, *, body: V2DomainsSubscriptionGrantsRequest | V2DomainsSubscriptionGrantsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSubscriptionGrantOutput, CreateSubscriptionGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a subsscription grant in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_grants.with_raw_response.create_subscription_grant("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSubscriptionGrantOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubscriptionGrantErrorBody
```

**Async**

```python
result = await async_client.subscription_grants.with_raw_response.create_subscription_grant("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSubscriptionGrantOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubscriptionGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the subscription grant is created. |
| <code>body</code> | <code>[V2DomainsSubscriptionGrantsRequest](amazon_datazone/models/v2_domains_subscription_grants_request.py) \| [V2DomainsSubscriptionGrantsRequestDict](amazon_datazone/models/v2_domains_subscription_grants_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateSubscriptionGrantOutput](amazon_datazone/models/create_subscription_grant_output.py), [CreateSubscriptionGrantErrorBody](amazon_datazone/errors/create_subscription_grant_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSubscriptionGrantOutput](amazon_datazone/models/create_subscription_grant_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSubscriptionGrantErrorBody](amazon_datazone/errors/create_subscription_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_subscription_grant(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[DeleteSubscriptionGrantOutput, DeleteSubscriptionGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes and subscription grant in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_grants.with_raw_response.delete_subscription_grant(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteSubscriptionGrantOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubscriptionGrantErrorBody
```

**Async**

```python
result = await async_client.subscription_grants.with_raw_response.delete_subscription_grant(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type DeleteSubscriptionGrantOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubscriptionGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain where the subscription grant is deleted. |
| <code>identifier</code> | <code>str</code> | The ID of the subscription grant that is deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[DeleteSubscriptionGrantOutput](amazon_datazone/models/delete_subscription_grant_output.py), [DeleteSubscriptionGrantErrorBody](amazon_datazone/errors/delete_subscription_grant_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[DeleteSubscriptionGrantOutput](amazon_datazone/models/delete_subscription_grant_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[DeleteSubscriptionGrantErrorBody](amazon_datazone/errors/delete_subscription_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_subscription_grant(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSubscriptionGrantOutput, GetSubscriptionGrantErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the subscription grant in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_grants.with_raw_response.get_subscription_grant(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSubscriptionGrantOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubscriptionGrantErrorBody
```

**Async**

```python
result = await async_client.subscription_grants.with_raw_response.get_subscription_grant(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSubscriptionGrantOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubscriptionGrantErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the subscription grant exists. |
| <code>identifier</code> | <code>str</code> | The ID of the subscription grant. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetSubscriptionGrantOutput](amazon_datazone/models/get_subscription_grant_output.py), [GetSubscriptionGrantErrorBody](amazon_datazone/errors/get_subscription_grant_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSubscriptionGrantOutput](amazon_datazone/models/get_subscription_grant_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSubscriptionGrantErrorBody](amazon_datazone/errors/get_subscription_grant_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_subscription_grants(domain_identifier: str, *, environment_id: str | None = None, subscription_target_id: str | None = None, subscribed_listing_id: str | None = None, subscription_id: str | None = None, owning_project_id: str | None = None, owning_iam_principal_arn: str | None = None, owning_user_id: str | None = None, owning_group_id: str | None = None, sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None, sort_order: SortOrderOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSubscriptionGrantsOutput, ListSubscriptionGrantsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists subscription grants.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_grants.with_raw_response.list_subscription_grants("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubscriptionGrantsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubscriptionGrantsErrorBody
```

**Async**

```python
result = await async_client.subscription_grants.with_raw_response.list_subscription_grants("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubscriptionGrantsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubscriptionGrantsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain. |
| <code>environment_id</code> | <code>str \| None</code> | The identifier of the Amazon DataZone environment.<br>**Default**: <code>None</code> |
| <code>subscription_target_id</code> | <code>str \| None</code> | The identifier of the subscription target.<br>**Default**: <code>None</code> |
| <code>subscribed_listing_id</code> | <code>str \| None</code> | The identifier of the subscribed listing.<br>**Default**: <code>None</code> |
| <code>subscription_id</code> | <code>str \| None</code> | The identifier of the subscription.<br>**Default**: <code>None</code> |
| <code>owning_project_id</code> | <code>str \| None</code> | The ID of the owning project of the subscription grants.<br>**Default**: <code>None</code> |
| <code>owning_iam_principal_arn</code> | <code>str \| None</code> | The ARN of the owning IAM principal.<br>**Default**: <code>None</code> |
| <code>owning_user_id</code> | <code>str \| None</code> | The ID of the owning user.<br>**Default**: <code>None</code> |
| <code>owning_group_id</code> | <code>str \| None</code> | The ID of the owning group.<br>**Default**: <code>None</code> |
| <code>sort_by</code> | <code>[SortByAmazonDataZoneNotebooksApiOrStr](amazon_datazone/models/enums/sort_by_amazon_data_zone_notebooks_api.py) \| None</code> | Specifies the way of sorting the results of this action.<br>**Default**: <code>None</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](amazon_datazone/models/enums/sort_order.py) \| None</code> | Specifies the sort order of this action.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of subscription grants to return in a single call to ListSubscriptionGrants. When the number of subscription grants to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListSubscriptionGrants to list the next set of subscription grants.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of subscription grants is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of subscription grants, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListSubscriptionGrants to list the next set of subscription grants.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListSubscriptionGrantsOutput](amazon_datazone/models/list_subscription_grants_output.py), [ListSubscriptionGrantsErrorBody](amazon_datazone/errors/list_subscription_grants_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSubscriptionGrantsOutput](amazon_datazone/models/list_subscription_grants_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSubscriptionGrantsErrorBody](amazon_datazone/errors/list_subscription_grants_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SubscriptionRequests

> Source: [SubscriptionRequests](amazon_datazone/apis/subscription_requests.py)

<details>
<summary><code>def create_subscription_request(domain_identifier: str, *, body: V2DomainsSubscriptionRequestsRequest | V2DomainsSubscriptionRequestsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSubscriptionRequestOutput, CreateSubscriptionRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a subscription request in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_requests.with_raw_response.create_subscription_request("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSubscriptionRequestOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubscriptionRequestErrorBody
```

**Async**

```python
result = await async_client.subscription_requests.with_raw_response.create_subscription_request("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSubscriptionRequestOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubscriptionRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the subscription request is created. |
| <code>body</code> | <code>[V2DomainsSubscriptionRequestsRequest](amazon_datazone/models/v2_domains_subscription_requests_request.py) \| [V2DomainsSubscriptionRequestsRequestDict](amazon_datazone/models/v2_domains_subscription_requests_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateSubscriptionRequestOutput](amazon_datazone/models/create_subscription_request_output.py), [CreateSubscriptionRequestErrorBody](amazon_datazone/errors/create_subscription_request_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSubscriptionRequestOutput](amazon_datazone/models/create_subscription_request_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSubscriptionRequestErrorBody](amazon_datazone/errors/create_subscription_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_subscription_request(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteSubscriptionRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a subscription request in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_requests.with_raw_response.delete_subscription_request(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubscriptionRequestErrorBody
```

**Async**

```python
result = await async_client.subscription_requests.with_raw_response.delete_subscription_request(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubscriptionRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the subscription request is deleted. |
| <code>identifier</code> | <code>str</code> | The ID of the subscription request that is deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;str, [DeleteSubscriptionRequestErrorBody](amazon_datazone/errors/delete_subscription_request_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteSubscriptionRequestErrorBody](amazon_datazone/errors/delete_subscription_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_subscription_request_details(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSubscriptionRequestDetailsOutput, GetSubscriptionRequestDetailsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the details of the specified subscription request.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_requests.with_raw_response.get_subscription_request_details(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSubscriptionRequestDetailsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubscriptionRequestDetailsErrorBody
```

**Async**

```python
result = await async_client.subscription_requests.with_raw_response.get_subscription_request_details(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSubscriptionRequestDetailsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubscriptionRequestDetailsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which to get the subscription request details. |
| <code>identifier</code> | <code>str</code> | The identifier of the subscription request the details of which to get. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetSubscriptionRequestDetailsOutput](amazon_datazone/models/get_subscription_request_details_output.py), [GetSubscriptionRequestDetailsErrorBody](amazon_datazone/errors/get_subscription_request_details_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSubscriptionRequestDetailsOutput](amazon_datazone/models/get_subscription_request_details_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSubscriptionRequestDetailsErrorBody](amazon_datazone/errors/get_subscription_request_details_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_subscription_requests(domain_identifier: str, *, status: StatusListSubscriptionRequestsOrStr | None = None, subscribed_listing_id: str | None = None, owning_project_id: str | None = None, owning_iam_principal_arn: str | None = None, approver_project_id: str | None = None, owning_user_id: str | None = None, owning_group_id: str | None = None, sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None, sort_order: SortOrderOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSubscriptionRequestsOutput, ListSubscriptionRequestsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists Amazon DataZone subscription requests.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_requests.with_raw_response.list_subscription_requests("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubscriptionRequestsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubscriptionRequestsErrorBody
```

**Async**

```python
result = await async_client.subscription_requests.with_raw_response.list_subscription_requests("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubscriptionRequestsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubscriptionRequestsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain. |
| <code>status</code> | <code>[StatusListSubscriptionRequestsOrStr](amazon_datazone/models/enums/status_list_subscription_requests.py) \| None</code> | Specifies the status of the subscription requests. This is not a required parameter, but if not specified, by default, Amazon DataZone returns only PENDING subscription requests.<br>**Default**: <code>None</code> |
| <code>subscribed_listing_id</code> | <code>str \| None</code> | The identifier of the subscribed listing.<br>**Default**: <code>None</code> |
| <code>owning_project_id</code> | <code>str \| None</code> | The identifier of the project for the subscription requests.<br>**Default**: <code>None</code> |
| <code>owning_iam_principal_arn</code> | <code>str \| None</code> | The ARN of the owning IAM principal.<br>**Default**: <code>None</code> |
| <code>approver_project_id</code> | <code>str \| None</code> | The identifier of the subscription request approver's project.<br>**Default**: <code>None</code> |
| <code>owning_user_id</code> | <code>str \| None</code> | The ID of the owning user.<br>**Default**: <code>None</code> |
| <code>owning_group_id</code> | <code>str \| None</code> | The ID of the owning group.<br>**Default**: <code>None</code> |
| <code>sort_by</code> | <code>[SortByAmazonDataZoneNotebooksApiOrStr](amazon_datazone/models/enums/sort_by_amazon_data_zone_notebooks_api.py) \| None</code> | Specifies the way to sort the results of this action.<br>**Default**: <code>None</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](amazon_datazone/models/enums/sort_order.py) \| None</code> | Specifies the sort order for the results of this action.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of subscription requests to return in a single call to ListSubscriptionRequests. When the number of subscription requests to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListSubscriptionRequests to list the next set of subscription requests.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of subscription requests is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of subscription requests, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListSubscriptionRequests to list the next set of subscription requests.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListSubscriptionRequestsOutput](amazon_datazone/models/list_subscription_requests_output.py), [ListSubscriptionRequestsErrorBody](amazon_datazone/errors/list_subscription_requests_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSubscriptionRequestsOutput](amazon_datazone/models/list_subscription_requests_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSubscriptionRequestsErrorBody](amazon_datazone/errors/list_subscription_requests_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_subscription_request(domain_identifier: str, identifier: str, *, body: V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequest | V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateSubscriptionRequestOutput, UpdateSubscriptionRequestErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates a specified subscription request in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_requests.with_raw_response.update_subscription_request(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateSubscriptionRequestOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubscriptionRequestErrorBody
```

**Async**

```python
result = await async_client.subscription_requests.with_raw_response.update_subscription_request(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateSubscriptionRequestOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubscriptionRequestErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which a subscription request is to be updated. |
| <code>identifier</code> | <code>str</code> | The identifier of the subscription request that is to be updated. |
| <code>body</code> | <code>[V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequest](amazon_datazone/models/v2_domains_subscription_requests_request_update_subscription_request.py) \| [V2DomainsSubscriptionRequestsRequestUpdateSubscriptionRequestDict](amazon_datazone/models/v2_domains_subscription_requests_request_update_subscription_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateSubscriptionRequestOutput](amazon_datazone/models/update_subscription_request_output.py), [UpdateSubscriptionRequestErrorBody](amazon_datazone/errors/update_subscription_request_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateSubscriptionRequestOutput](amazon_datazone/models/update_subscription_request_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateSubscriptionRequestErrorBody](amazon_datazone/errors/update_subscription_request_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## SubscriptionTargets

> Source: [SubscriptionTargets](amazon_datazone/apis/subscription_targets.py)

<details>
<summary><code>def create_subscription_target(domain_identifier: str, environment_identifier: str, *, body: V2DomainsEnvironmentsSubscriptionTargetsRequest | V2DomainsEnvironmentsSubscriptionTargetsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSubscriptionTargetOutput, CreateSubscriptionTargetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a subscription target in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_targets.with_raw_response.create_subscription_target(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSubscriptionTargetOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubscriptionTargetErrorBody
```

**Async**

```python
result = await async_client.subscription_targets.with_raw_response.create_subscription_target(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSubscriptionTargetOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubscriptionTargetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which subscription target is created. |
| <code>environment_identifier</code> | <code>str</code> | The ID of the environment in which subscription target is created. |
| <code>body</code> | <code>[V2DomainsEnvironmentsSubscriptionTargetsRequest](amazon_datazone/models/v2_domains_environments_subscription_targets_request.py) \| [V2DomainsEnvironmentsSubscriptionTargetsRequestDict](amazon_datazone/models/v2_domains_environments_subscription_targets_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateSubscriptionTargetOutput](amazon_datazone/models/create_subscription_target_output.py), [CreateSubscriptionTargetErrorBody](amazon_datazone/errors/create_subscription_target_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSubscriptionTargetOutput](amazon_datazone/models/create_subscription_target_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSubscriptionTargetErrorBody](amazon_datazone/errors/create_subscription_target_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def delete_subscription_target(domain_identifier: str, environment_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[str, DeleteSubscriptionTargetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes a subscription target in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_targets.with_raw_response.delete_subscription_target(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubscriptionTargetErrorBody
```

**Async**

```python
result = await async_client.subscription_targets.with_raw_response.delete_subscription_target(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type str
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteSubscriptionTargetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the subscription target is deleted. |
| <code>environment_identifier</code> | <code>str</code> | The ID of the Amazon DataZone environment in which the subscription target is deleted. |
| <code>identifier</code> | <code>str</code> | The ID of the subscription target that is deleted. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;str, [DeleteSubscriptionTargetErrorBody](amazon_datazone/errors/delete_subscription_target_error.py)&#93;</code>

**On `Success`**: `payload` is <code>str</code> -- Success

**On `Failure`**: `error` is <code>[DeleteSubscriptionTargetErrorBody](amazon_datazone/errors/delete_subscription_target_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_subscription_target(domain_identifier: str, environment_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSubscriptionTargetOutput, GetSubscriptionTargetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the subscription target in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_targets.with_raw_response.get_subscription_target(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSubscriptionTargetOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubscriptionTargetErrorBody
```

**Async**

```python
result = await async_client.subscription_targets.with_raw_response.get_subscription_target(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSubscriptionTargetOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubscriptionTargetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the subscription target exists. |
| <code>environment_identifier</code> | <code>str</code> | The ID of the environment associated with the subscription target. |
| <code>identifier</code> | <code>str</code> | The ID of the subscription target. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetSubscriptionTargetOutput](amazon_datazone/models/get_subscription_target_output.py), [GetSubscriptionTargetErrorBody](amazon_datazone/errors/get_subscription_target_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSubscriptionTargetOutput](amazon_datazone/models/get_subscription_target_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSubscriptionTargetErrorBody](amazon_datazone/errors/get_subscription_target_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_subscription_targets(domain_identifier: str, environment_identifier: str, *, sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None, sort_order: SortOrderOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSubscriptionTargetsOutput, ListSubscriptionTargetsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists subscription targets in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_targets.with_raw_response.list_subscription_targets(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubscriptionTargetsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubscriptionTargetsErrorBody
```

**Async**

```python
result = await async_client.subscription_targets.with_raw_response.list_subscription_targets(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubscriptionTargetsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubscriptionTargetsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain where you want to list subscription targets. |
| <code>environment_identifier</code> | <code>str</code> | The identifier of the environment where you want to list subscription targets. |
| <code>sort_by</code> | <code>[SortByAmazonDataZoneNotebooksApiOrStr](amazon_datazone/models/enums/sort_by_amazon_data_zone_notebooks_api.py) \| None</code> | Specifies the way in which the results of this action are to be sorted.<br>**Default**: <code>None</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](amazon_datazone/models/enums/sort_order.py) \| None</code> | Specifies the sort order for the results of this action.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of subscription targets to return in a single call to ListSubscriptionTargets. When the number of subscription targets to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListSubscriptionTargets to list the next set of subscription targets.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of subscription targets is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of subscription targets, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListSubscriptionTargets to list the next set of subscription targets.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListSubscriptionTargetsOutput](amazon_datazone/models/list_subscription_targets_output.py), [ListSubscriptionTargetsErrorBody](amazon_datazone/errors/list_subscription_targets_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSubscriptionTargetsOutput](amazon_datazone/models/list_subscription_targets_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSubscriptionTargetsErrorBody](amazon_datazone/errors/list_subscription_targets_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_subscription_target(domain_identifier: str, environment_identifier: str, identifier: str, *, body: V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequest | V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateSubscriptionTargetOutput, UpdateSubscriptionTargetErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified subscription target in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscription_targets.with_raw_response.update_subscription_target(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateSubscriptionTargetOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubscriptionTargetErrorBody
```

**Async**

```python
result = await async_client.subscription_targets.with_raw_response.update_subscription_target(
    "some example string", "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateSubscriptionTargetOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateSubscriptionTargetErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which a subscription target is to be updated. |
| <code>environment_identifier</code> | <code>str</code> | The identifier of the environment in which a subscription target is to be updated. |
| <code>identifier</code> | <code>str</code> | Identifier of the subscription target that is to be updated. |
| <code>body</code> | <code>[V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequest](amazon_datazone/models/v2_domains_environments_subscription_targets_identifier_request.py) \| [V2DomainsEnvironmentsSubscriptionTargetsIdentifierRequestDict](amazon_datazone/models/v2_domains_environments_subscription_targets_identifier_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateSubscriptionTargetOutput](amazon_datazone/models/update_subscription_target_output.py), [UpdateSubscriptionTargetErrorBody](amazon_datazone/errors/update_subscription_target_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateSubscriptionTargetOutput](amazon_datazone/models/update_subscription_target_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateSubscriptionTargetErrorBody](amazon_datazone/errors/update_subscription_target_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Subscriptions

> Source: [Subscriptions](amazon_datazone/apis/subscriptions.py)

<details>
<summary><code>def create_subscription_request2(domain_identifier: str, *, body: V2DomainsSubscriptionRequestsRequest | V2DomainsSubscriptionRequestsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateSubscriptionRequestOutput, CreateSubscriptionRequest2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a subscription request in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscriptions.with_raw_response.create_subscription_request2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSubscriptionRequestOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubscriptionRequest2ErrorBody
```

**Async**

```python
result = await async_client.subscriptions.with_raw_response.create_subscription_request2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateSubscriptionRequestOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateSubscriptionRequest2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the subscription request is created. |
| <code>body</code> | <code>[V2DomainsSubscriptionRequestsRequest](amazon_datazone/models/v2_domains_subscription_requests_request.py) \| [V2DomainsSubscriptionRequestsRequestDict](amazon_datazone/models/v2_domains_subscription_requests_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateSubscriptionRequestOutput](amazon_datazone/models/create_subscription_request_output.py), [CreateSubscriptionRequest2ErrorBody](amazon_datazone/errors/create_subscription_request2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateSubscriptionRequestOutput](amazon_datazone/models/create_subscription_request_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateSubscriptionRequest2ErrorBody](amazon_datazone/errors/create_subscription_request2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_subscription(domain_identifier: str, identifier: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetSubscriptionOutput, GetSubscriptionErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a subscription in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscriptions.with_raw_response.get_subscription("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSubscriptionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubscriptionErrorBody
```

**Async**

```python
result = await async_client.subscriptions.with_raw_response.get_subscription(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetSubscriptionOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetSubscriptionErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which the subscription exists. |
| <code>identifier</code> | <code>str</code> | The ID of the subscription. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetSubscriptionOutput](amazon_datazone/models/get_subscription_output.py), [GetSubscriptionErrorBody](amazon_datazone/errors/get_subscription_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetSubscriptionOutput](amazon_datazone/models/get_subscription_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetSubscriptionErrorBody](amazon_datazone/errors/get_subscription_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_subscription_requests2(domain_identifier: str, *, status: StatusListSubscriptionRequestsOrStr | None = None, subscribed_listing_id: str | None = None, owning_project_id: str | None = None, owning_iam_principal_arn: str | None = None, approver_project_id: str | None = None, owning_user_id: str | None = None, owning_group_id: str | None = None, sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None, sort_order: SortOrderOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSubscriptionRequestsOutput, ListSubscriptionRequests2ErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists Amazon DataZone subscription requests.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscriptions.with_raw_response.list_subscription_requests2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubscriptionRequestsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubscriptionRequests2ErrorBody
```

**Async**

```python
result = await async_client.subscriptions.with_raw_response.list_subscription_requests2("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubscriptionRequestsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubscriptionRequests2ErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain. |
| <code>status</code> | <code>[StatusListSubscriptionRequestsOrStr](amazon_datazone/models/enums/status_list_subscription_requests.py) \| None</code> | Specifies the status of the subscription requests. This is not a required parameter, but if not specified, by default, Amazon DataZone returns only PENDING subscription requests.<br>**Default**: <code>None</code> |
| <code>subscribed_listing_id</code> | <code>str \| None</code> | The identifier of the subscribed listing.<br>**Default**: <code>None</code> |
| <code>owning_project_id</code> | <code>str \| None</code> | The identifier of the project for the subscription requests.<br>**Default**: <code>None</code> |
| <code>owning_iam_principal_arn</code> | <code>str \| None</code> | The ARN of the owning IAM principal.<br>**Default**: <code>None</code> |
| <code>approver_project_id</code> | <code>str \| None</code> | The identifier of the subscription request approver's project.<br>**Default**: <code>None</code> |
| <code>owning_user_id</code> | <code>str \| None</code> | The ID of the owning user.<br>**Default**: <code>None</code> |
| <code>owning_group_id</code> | <code>str \| None</code> | The ID of the owning group.<br>**Default**: <code>None</code> |
| <code>sort_by</code> | <code>[SortByAmazonDataZoneNotebooksApiOrStr](amazon_datazone/models/enums/sort_by_amazon_data_zone_notebooks_api.py) \| None</code> | Specifies the way to sort the results of this action.<br>**Default**: <code>None</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](amazon_datazone/models/enums/sort_order.py) \| None</code> | Specifies the sort order for the results of this action.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of subscription requests to return in a single call to ListSubscriptionRequests. When the number of subscription requests to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListSubscriptionRequests to list the next set of subscription requests.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of subscription requests is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of subscription requests, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListSubscriptionRequests to list the next set of subscription requests.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListSubscriptionRequestsOutput](amazon_datazone/models/list_subscription_requests_output.py), [ListSubscriptionRequests2ErrorBody](amazon_datazone/errors/list_subscription_requests2_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSubscriptionRequestsOutput](amazon_datazone/models/list_subscription_requests_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSubscriptionRequests2ErrorBody](amazon_datazone/errors/list_subscription_requests2_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_subscriptions(domain_identifier: str, *, subscription_request_identifier: str | None = None, status: StatusListSubscriptionsOrStr | None = None, subscribed_listing_id: str | None = None, owning_project_id: str | None = None, owning_iam_principal_arn: str | None = None, owning_user_id: str | None = None, owning_group_id: str | None = None, approver_project_id: str | None = None, sort_by: SortByAmazonDataZoneNotebooksApiOrStr | None = None, sort_order: SortOrderOrStr | None = None, max_results: int | None = None, next_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListSubscriptionsOutput, ListSubscriptionsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists subscriptions in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.subscriptions.with_raw_response.list_subscriptions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubscriptionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubscriptionsErrorBody
```

**Async**

```python
result = await async_client.subscriptions.with_raw_response.list_subscriptions("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListSubscriptionsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListSubscriptionsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain. |
| <code>subscription_request_identifier</code> | <code>str \| None</code> | The identifier of the subscription request for the subscriptions that you want to list.<br>**Default**: <code>None</code> |
| <code>status</code> | <code>[StatusListSubscriptionsOrStr](amazon_datazone/models/enums/status_list_subscriptions.py) \| None</code> | The status of the subscriptions that you want to list. This is not a required parameter, but if not provided, by default, Amazon DataZone returns only APPROVED subscriptions.<br>**Default**: <code>None</code> |
| <code>subscribed_listing_id</code> | <code>str \| None</code> | The identifier of the subscribed listing for the subscriptions that you want to list.<br>**Default**: <code>None</code> |
| <code>owning_project_id</code> | <code>str \| None</code> | The identifier of the owning project.<br>**Default**: <code>None</code> |
| <code>owning_iam_principal_arn</code> | <code>str \| None</code> | The ARN of the owning IAM principal.<br>**Default**: <code>None</code> |
| <code>owning_user_id</code> | <code>str \| None</code> | The ID of the owning user.<br>**Default**: <code>None</code> |
| <code>owning_group_id</code> | <code>str \| None</code> | The ID of the owning group.<br>**Default**: <code>None</code> |
| <code>approver_project_id</code> | <code>str \| None</code> | The identifier of the project for the subscription's approver.<br>**Default**: <code>None</code> |
| <code>sort_by</code> | <code>[SortByAmazonDataZoneNotebooksApiOrStr](amazon_datazone/models/enums/sort_by_amazon_data_zone_notebooks_api.py) \| None</code> | Specifies the way in which the results of this action are to be sorted.<br>**Default**: <code>None</code> |
| <code>sort_order</code> | <code>[SortOrderOrStr](amazon_datazone/models/enums/sort_order.py) \| None</code> | Specifies the sort order for the results of this action.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of subscriptions to return in a single call to ListSubscriptions. When the number of subscriptions to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListSubscriptions to list the next set of Subscriptions.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of subscriptions is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of subscriptions, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListSubscriptions to list the next set of subscriptions.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListSubscriptionsOutput](amazon_datazone/models/list_subscriptions_output.py), [ListSubscriptionsErrorBody](amazon_datazone/errors/list_subscriptions_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListSubscriptionsOutput](amazon_datazone/models/list_subscriptions_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListSubscriptionsErrorBody](amazon_datazone/errors/list_subscriptions_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## Tags

> Source: [Tags](amazon_datazone/apis/tags.py)

<details>
<summary><code>def list_tags_for_resource(resource_arn: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTagsForResourceResponse, ListTagsForResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists tags for the specified resource in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.list_tags_for_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTagsForResourceResponse
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTagsForResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource whose tags you want to list. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListTagsForResourceResponse](amazon_datazone/models/list_tags_for_resource_response.py), [ListTagsForResourceErrorBody](amazon_datazone/errors/list_tags_for_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTagsForResourceResponse](amazon_datazone/models/list_tags_for_resource_response.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTagsForResourceErrorBody](amazon_datazone/errors/list_tags_for_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def tag_resource(resource_arn: str, *, body: TagsRequest | TagsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], TagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Tags a resource in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.tag_resource("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type TagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource to be tagged in Amazon DataZone. |
| <code>body</code> | <code>[TagsRequest](amazon_datazone/models/tags_request.py) \| [TagsRequestDict](amazon_datazone/models/tags_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [TagResourceErrorBody](amazon_datazone/errors/tag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[TagResourceErrorBody](amazon_datazone/errors/tag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def untag_resource(resource_arn: str, tag_keys: list[str], *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], UntagResourceErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Untags a resource in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

**Async**

```python
result = await async_client.tags.with_raw_response.untag_resource("some example string", ["some example string"])
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UntagResourceErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>resource_arn</code> | <code>str</code> | The ARN of the resource to be untagged in Amazon DataZone. |
| <code>tag_keys</code> | <code>list&#91;str&#93;</code> | Specifies the tag keys for the UntagResource action. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [UntagResourceErrorBody](amazon_datazone/errors/untag_resource_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[UntagResourceErrorBody](amazon_datazone/errors/untag_resource_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## TimeSeriesDataPoints

> Source: [TimeSeriesDataPoints](amazon_datazone/apis/time_series_data_points.py)

<details>
<summary><code>def delete_time_series_data_points(domain_identifier: str, entity_identifier: str, entity_type: EntityTypeVariantEbmuhkOrStr, form_name: str, *, client_token: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[dict[str, Any], DeleteTimeSeriesDataPointsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Deletes the specified time series form for the specified asset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.time_series_data_points.with_raw_response.delete_time_series_data_points(
    "some example string", "some example string", EntityTypeVariantEbmuhk.ASSET, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTimeSeriesDataPointsErrorBody
```

**Async**

```python
result = await async_client.time_series_data_points.with_raw_response.delete_time_series_data_points(
    "some example string", "some example string", EntityTypeVariantEbmuhk.ASSET, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type dict[str, Any]
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type DeleteTimeSeriesDataPointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain that houses the asset for which you want to delete a time series form. |
| <code>entity_identifier</code> | <code>str</code> | The ID of the asset for which you want to delete a time series form. |
| <code>entity_type</code> | <code>[EntityTypeVariantEbmuhkOrStr](amazon_datazone/models/enums/entity_type_variant_ebmuhk.py)</code> | The type of the asset for which you want to delete a time series form. |
| <code>form_name</code> | <code>str</code> | The name of the time series form that you want to delete. |
| <code>client_token</code> | <code>str \| None</code> | A unique, case-sensitive identifier to ensure idempotency of the request. This field is automatically populated if not provided.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;dict&#91;str, Any&#93;, [DeleteTimeSeriesDataPointsErrorBody](amazon_datazone/errors/delete_time_series_data_points_error.py)&#93;</code>

**On `Success`**: `payload` is <code>dict&#91;str, Any&#93;</code> -- Success

**On `Failure`**: `error` is <code>[DeleteTimeSeriesDataPointsErrorBody](amazon_datazone/errors/delete_time_series_data_points_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_time_series_data_point(domain_identifier: str, entity_identifier: str, entity_type: EntityTypeVariantEbmuhkOrStr, identifier: str, form_name: str, *, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetTimeSeriesDataPointOutput, GetTimeSeriesDataPointErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets the existing data point for the asset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.time_series_data_points.with_raw_response.get_time_series_data_point(
    "some example string",
    "some example string",
    EntityTypeVariantEbmuhk.ASSET,
    "some example string",
    "some example string",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTimeSeriesDataPointOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTimeSeriesDataPointErrorBody
```

**Async**

```python
result = await async_client.time_series_data_points.with_raw_response.get_time_series_data_point(
    "some example string",
    "some example string",
    EntityTypeVariantEbmuhk.ASSET,
    "some example string",
    "some example string",
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetTimeSeriesDataPointOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetTimeSeriesDataPointErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain that houses the asset for which you want to get the data point. |
| <code>entity_identifier</code> | <code>str</code> | The ID of the asset for which you want to get the data point. |
| <code>entity_type</code> | <code>[EntityTypeVariantEbmuhkOrStr](amazon_datazone/models/enums/entity_type_variant_ebmuhk.py)</code> | The type of the asset for which you want to get the data point. |
| <code>identifier</code> | <code>str</code> | The ID of the data point that you want to get. |
| <code>form_name</code> | <code>str</code> | The name of the time series form that houses the data point that you want to get. |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetTimeSeriesDataPointOutput](amazon_datazone/models/get_time_series_data_point_output.py), [GetTimeSeriesDataPointErrorBody](amazon_datazone/errors/get_time_series_data_point_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetTimeSeriesDataPointOutput](amazon_datazone/models/get_time_series_data_point_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetTimeSeriesDataPointErrorBody](amazon_datazone/errors/get_time_series_data_point_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def list_time_series_data_points(domain_identifier: str, entity_identifier: str, entity_type: EntityTypeVariantEbmuhkOrStr, form_name: str, *, started_at: str | None = None, ended_at: str | None = None, next_token: str | None = None, max_results: int | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[ListTimeSeriesDataPointsOutput, ListTimeSeriesDataPointsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Lists time series data points.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.time_series_data_points.with_raw_response.list_time_series_data_points(
    "some example string", "some example string", EntityTypeVariantEbmuhk.ASSET, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTimeSeriesDataPointsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTimeSeriesDataPointsErrorBody
```

**Async**

```python
result = await async_client.time_series_data_points.with_raw_response.list_time_series_data_points(
    "some example string", "some example string", EntityTypeVariantEbmuhk.ASSET, "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type ListTimeSeriesDataPointsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type ListTimeSeriesDataPointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain that houses the assets for which you want to list time series data points. |
| <code>entity_identifier</code> | <code>str</code> | The ID of the asset for which you want to list data points. |
| <code>entity_type</code> | <code>[EntityTypeVariantEbmuhkOrStr](amazon_datazone/models/enums/entity_type_variant_ebmuhk.py)</code> | The type of the asset for which you want to list data points. |
| <code>form_name</code> | <code>str</code> | The name of the time series data points form. |
| <code>started_at</code> | <code>str \| None</code> | The timestamp at which the data points that you want to list started.<br>**Default**: <code>None</code> |
| <code>ended_at</code> | <code>str \| None</code> | The timestamp at which the data points that you wanted to list ended.<br>**Default**: <code>None</code> |
| <code>next_token</code> | <code>str \| None</code> | When the number of data points is greater than the default value for the MaxResults parameter, or if you explicitly specify a value for MaxResults that is less than the number of data points, the response includes a pagination token named NextToken. You can specify this NextToken value in a subsequent call to ListTimeSeriesDataPoints to list the next set of data points.<br>**Default**: <code>None</code> |
| <code>max_results</code> | <code>int \| None</code> | The maximum number of data points to return in a single call to ListTimeSeriesDataPoints. When the number of data points to be listed is greater than the value of MaxResults, the response contains a NextToken value that you can use in a subsequent call to ListTimeSeriesDataPoints to list the next set of data points.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[ListTimeSeriesDataPointsOutput](amazon_datazone/models/list_time_series_data_points_output.py), [ListTimeSeriesDataPointsErrorBody](amazon_datazone/errors/list_time_series_data_points_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[ListTimeSeriesDataPointsOutput](amazon_datazone/models/list_time_series_data_points_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[ListTimeSeriesDataPointsErrorBody](amazon_datazone/errors/list_time_series_data_points_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def post_time_series_data_points(domain_identifier: str, entity_identifier: str, entity_type: EntityTypeVariantEbmuhkOrStr, *, body: V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequest | V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[PostTimeSeriesDataPointsOutput, PostTimeSeriesDataPointsErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Posts time series data points to Amazon DataZone for the specified asset.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.time_series_data_points.with_raw_response.post_time_series_data_points(
    "some example string", "some example string", EntityTypeVariantEbmuhk.ASSET
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PostTimeSeriesDataPointsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostTimeSeriesDataPointsErrorBody
```

**Async**

```python
result = await async_client.time_series_data_points.with_raw_response.post_time_series_data_points(
    "some example string", "some example string", EntityTypeVariantEbmuhk.ASSET
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type PostTimeSeriesDataPointsOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type PostTimeSeriesDataPointsErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The ID of the Amazon DataZone domain in which you want to post time series data points. |
| <code>entity_identifier</code> | <code>str</code> | The ID of the asset for which you want to post time series data points. |
| <code>entity_type</code> | <code>[EntityTypeVariantEbmuhkOrStr](amazon_datazone/models/enums/entity_type_variant_ebmuhk.py)</code> | The type of the asset for which you want to post data points. |
| <code>body</code> | <code>[V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequest](amazon_datazone/models/v2_domains_entities_entity_identifier_time_series_data_points_request.py) \| [V2DomainsEntitiesEntityIdentifierTimeSeriesDataPointsRequestDict](amazon_datazone/models/v2_domains_entities_entity_identifier_time_series_data_points_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[PostTimeSeriesDataPointsOutput](amazon_datazone/models/post_time_series_data_points_output.py), [PostTimeSeriesDataPointsErrorBody](amazon_datazone/errors/post_time_series_data_points_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[PostTimeSeriesDataPointsOutput](amazon_datazone/models/post_time_series_data_points_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[PostTimeSeriesDataPointsErrorBody](amazon_datazone/errors/post_time_series_data_points_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 402 | <code>[ServiceQuotaExceededException](amazon_datazone/models/service_quota_exceeded_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 409 | <code>[ConflictException](amazon_datazone/models/conflict_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

## UserProfiles

> Source: [UserProfiles](amazon_datazone/apis/user_profiles.py)

<details>
<summary><code>def create_user_profile(domain_identifier: str, *, body: V2DomainsUserProfilesRequest | V2DomainsUserProfilesRequestDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[CreateUserProfileOutput, CreateUserProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Creates a user profile in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_profiles.with_raw_response.create_user_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateUserProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserProfileErrorBody
```

**Async**

```python
result = await async_client.user_profiles.with_raw_response.create_user_profile("some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type CreateUserProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type CreateUserProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which a user profile is created. |
| <code>body</code> | <code>[V2DomainsUserProfilesRequest](amazon_datazone/models/v2_domains_user_profiles_request.py) \| [V2DomainsUserProfilesRequestDict](amazon_datazone/models/v2_domains_user_profiles_request.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[CreateUserProfileOutput](amazon_datazone/models/create_user_profile_output.py), [CreateUserProfileErrorBody](amazon_datazone/errors/create_user_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[CreateUserProfileOutput](amazon_datazone/models/create_user_profile_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[CreateUserProfileErrorBody](amazon_datazone/errors/create_user_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def get_user_profile(domain_identifier: str, user_identifier: str, *, type_: TypeGetUserProfileOrStr | None = None, session_name: str | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[GetUserProfileOutput, GetUserProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Gets a user profile in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_profiles.with_raw_response.get_user_profile("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetUserProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserProfileErrorBody
```

**Async**

```python
result = await async_client.user_profiles.with_raw_response.get_user_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type GetUserProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type GetUserProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | the ID of the Amazon DataZone domain the data portal of which you want to get. |
| <code>user_identifier</code> | <code>str</code> | The identifier of the user for which you want to get the user profile. |
| <code>type_</code> | <code>[TypeGetUserProfileOrStr](amazon_datazone/models/enums/type_get_user_profile.py) \| None</code> | The type of the user profile.<br>**Default**: <code>None</code> |
| <code>session_name</code> | <code>str \| None</code> | The session name for IAM role sessions.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[GetUserProfileOutput](amazon_datazone/models/get_user_profile_output.py), [GetUserProfileErrorBody](amazon_datazone/errors/get_user_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[GetUserProfileOutput](amazon_datazone/models/get_user_profile_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[GetUserProfileErrorBody](amazon_datazone/errors/get_user_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

<details>
<summary><code>def update_user_profile(domain_identifier: str, user_identifier: str, *, body: V2DomainsUserProfilesRequestUpdateUserProfile | V2DomainsUserProfilesRequestUpdateUserProfileDict | None = None, request_options: RequestOptionsOrDict | None = None) -> ApiResult[UpdateUserProfileOutput, UpdateUserProfileErrorBody]</code></summary>

<dl>
<dd>

### Description

<dl>
<dd>

Updates the specified user profile in Amazon DataZone.

</dd>
</dl>

### Usage

<dl>
<dd>

**Sync**

```python
result = client.user_profiles.with_raw_response.update_user_profile("some example string", "some example string")
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateUserProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUserProfileErrorBody
```

**Async**

```python
result = await async_client.user_profiles.with_raw_response.update_user_profile(
    "some example string", "some example string"
)
match result:
    case Success(payload=payload):
        ...  # TODO: Handle 'payload' of type UpdateUserProfileOutput
    case Failure(error=error):
        ...  # TODO: Handle 'error' of type UpdateUserProfileErrorBody
```

</dd>
</dl>

### Parameters

<dl>
<dd>

| Name | Type | Description |
| --- | --- | --- |
| <code>domain_identifier</code> | <code>str</code> | The identifier of the Amazon DataZone domain in which a user profile is updated. |
| <code>user_identifier</code> | <code>str</code> | The identifier of the user whose user profile is to be updated. |
| <code>body</code> | <code>[V2DomainsUserProfilesRequestUpdateUserProfile](amazon_datazone/models/v2_domains_user_profiles_request_update_user_profile.py) \| [V2DomainsUserProfilesRequestUpdateUserProfileDict](amazon_datazone/models/v2_domains_user_profiles_request_update_user_profile.py) \| None</code> | The request body.<br>**Default**: <code>None</code> |
| <code>request_options</code> | <code>[RequestOptionsOrDict](amazon_datazone/core/request_options.py) \| None</code> | Per-call overrides for this one request, such as a timeout, extra headers, or its retry count and statuses. |

</dd>
</dl>

### Response

<dl>
<dd>

**Returns**: <code>[ApiResult](amazon_datazone/core/results.py)&#91;[UpdateUserProfileOutput](amazon_datazone/models/update_user_profile_output.py), [UpdateUserProfileErrorBody](amazon_datazone/errors/update_user_profile_error.py)&#93;</code>

**On `Success`**: `payload` is <code>[UpdateUserProfileOutput](amazon_datazone/models/update_user_profile_output.py)</code> -- Success

**On `Failure`**: `error` is <code>[UpdateUserProfileErrorBody](amazon_datazone/errors/update_user_profile_error.py)</code>

Mapped in first-match order -- an earlier row wins over a later range that also covers the status:

| Status | `error` is |
| --- | --- |
| 400 | <code>[ValidationException](amazon_datazone/models/validation_exception.py)</code> |
| 401 | <code>[UnauthorizedException](amazon_datazone/models/unauthorized_exception.py)</code> |
| 403 | <code>[AccessDeniedException](amazon_datazone/models/access_denied_exception.py)</code> |
| 404 | <code>[ResourceNotFoundException](amazon_datazone/models/resource_not_found_exception.py)</code> |
| 429 | <code>[ThrottlingException](amazon_datazone/models/throttling_exception.py)</code> |
| 500 | <code>[InternalServerException](amazon_datazone/models/internal_server_exception.py)</code> |
| anything unmapped | <code>[RawError](amazon_datazone/core/results.py)</code> |

</dd>
</dl>

</dd>
</dl>

</details>

