"""
Tool schema resolver for OpenAI-compatible chat model backends.
"""
import copy


def _inline_refs(schema: dict, defs: dict) -> dict:
    """Replace $ref pointers with their inline definitions."""
    if "$ref" in schema:
        ref_key = schema["$ref"].split("/")[-1]
        return dict(defs.get(ref_key, schema))
    if "properties" in schema:
        schema["properties"] = {
            k: _inline_refs(v, defs) for k, v in schema["properties"].items()
        }
    return schema


def _drop_unsupported_keys(schema: dict) -> None:
    """Remove JSON Schema keys that the OpenAI strict-mode endpoint rejects."""
    for key in ("$schema", "title", "examples", "default"):
        schema.pop(key, None)
    for prop in schema.get("properties", {}).values():
        _drop_unsupported_keys(prop)


def _resolve_tool_choice(tools: list[dict]) -> list[dict]:
    """
    Normalise caller-supplied tool dicts for the OpenAI request body.

    Caller-owned tool dicts may be reused across invocations. Shallow-copy
    each entry so the strict-mode normalization below cannot leak back into
    the caller's schema definitions.
    """
    tools = [dict(t) for t in tools]
    for idx, tool in enumerate(tools):
        fn = tool.get("function") or {}
        parameters = fn.get("parameters") or {}

        if "$defs" in parameters:
            parameters = _inline_refs(parameters, parameters.pop("$defs", {}))

        # Strict mode requires additionalProperties=False at every object level
        # and rejects oneOf at the top level. Apply both transforms.
        parameters = copy.deepcopy(parameters)
        parameters.setdefault("additionalProperties", False)
        _drop_unsupported_keys(parameters)
        fn["parameters"] = parameters
        tool["function"] = fn
        tools[idx] = tool
    return tools
