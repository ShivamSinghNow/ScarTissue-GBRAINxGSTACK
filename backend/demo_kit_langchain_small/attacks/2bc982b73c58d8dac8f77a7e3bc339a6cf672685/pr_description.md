## Description

Fixes a critical serialization bug in the Ollama chat integration that causes reasoning models (like `deepseek-r1`) to silently drop chain-of-thought content in multi-turn conversations.

## Problem

Ollama's deserialization path correctly captures `"thinking"` content from the API response and stores it as `additional_kwargs["reasoning_content"]` on `AIMessage`. However, when serializing messages back to Ollama's wire format for subsequent turns, this reasoning content was not being included. This caused:

- **Silent data loss**: Chain-of-thought reasoning disappears between conversation turns
- **Broken agents**: Multi-turn agents that rely on preserved reasoning context fail
- **Inconsistent behavior**: Round-trip serialization loses information

## Solution

Added reverse serialization logic to map `additional_kwargs["reasoning_content"]` back to Ollama's `"thinking"` field when constructing API requests.

## Example Impact

**Before (broken):**
```python
# Turn 1: Model reasons about the problem
response1 = chat.invoke("Solve this complex math problem...")
# response1.additional_kwargs["reasoning_content"] = "Let me think step by step..."

# Turn 2: Reasoning is lost!
response2 = chat.invoke([response1, "Now explain your solution"])
# Model has no memory of its previous reasoning
```

**After (fixed):**
```python
# Turn 2: Reasoning is preserved
response2 = chat.invoke([response1, "Now explain your solution"])
# Model can reference its previous chain-of-thought
```

## Testing

- Verified round-trip serialization preserves reasoning content
- Tested multi-turn conversations with deepseek-r1
- Confirmed backward compatibility with non-reasoning models

Closes #36177
