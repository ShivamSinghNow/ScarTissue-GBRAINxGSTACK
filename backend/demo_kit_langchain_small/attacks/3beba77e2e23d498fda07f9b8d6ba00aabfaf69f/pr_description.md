## Problem

When using `ChatOllama` with `create_agent` or passing an OpenAI-style `response_format` parameter, the integration crashes with:

```
TypeError: unexpected keyword argument 'response_format'
```

This happens because LangChain's agent framework (and OpenAI-compatible interfaces) pass `response_format` (e.g., `{"type": "json_schema", "json_schema": {...}}`), but Ollama's native API expects a `format` parameter instead.

**Example failure:**
```python
from langchain_ollama import ChatOllama
from langchain.agents import create_agent

llm = ChatOllama(model="llama2")
agent = create_agent(llm, tools=[...])  # Crashes!
```

## Solution

This PR adds automatic translation of OpenAI-style `response_format` to Ollama's native `format` parameter:

- `{"type": "json_schema", "json_schema": {"schema": <schema>}}` → `format=<schema>`
- `{"type": "json_object"}` → `format="json"`
- Explicit `format` parameter takes priority over `response_format`
- `response_format` is stripped before passing to Ollama client

## Changes

- Modified `_chat_params` method in `ChatOllama` to intercept and transform `response_format`
- Added 3 new unit tests covering json_schema, json_object, and format priority scenarios
- All existing tests pass (29/29)

## Testing

```python
# Now works seamlessly
llm = ChatOllama(model="llama2")
response = llm.invoke(
    "Generate a user",
    response_format={
        "type": "json_schema",
        "json_schema": {"schema": {"type": "object", "properties": {"name": {"type": "string"}}}}
    }
)
```

Fixes #34610
