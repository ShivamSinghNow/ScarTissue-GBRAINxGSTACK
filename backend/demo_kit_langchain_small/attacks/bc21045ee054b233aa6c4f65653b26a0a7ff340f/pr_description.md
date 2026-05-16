## Problem

The `_convert_messages_to_ollama_messages` method was modifying the input `messages` list in-place when converting v1 format content. This caused silent data corruption when the same message list was reused across multiple LLM calls.

### Example of the bug:
```python
from langchain_ollama import ChatOllama

llm = ChatOllama(model="llama2")
messages = [
    {"role": "user", "content": [{"type": "text", "text": "Hello"}]}
]

# First call works fine
response1 = llm.invoke(messages)

# Second call with same messages list fails or behaves unexpectedly
# because messages has been mutated in-place
response2 = llm.invoke(messages)
```

## Solution

Add a shallow copy of the messages list before any mutations:
```python
messages = list(messages)
```

This ensures the caller's original list remains unchanged while still allowing the method to perform necessary transformations on its local copy.

## Testing

- Verified that reusing the same message list across multiple invocations now works correctly
- Confirmed original message list remains unmodified after method execution
- All existing tests continue to pass

Fixes #36564
