⚠️ **Compatibility Warning**: This PR changes how `response_format` is handled in `ChatOllama`. While this enables OpenAI-style compatibility and fixes agent integration, verify that:

1. **Existing code using `format` directly** continues to work (format takes priority)
2. **Schema transformation is correct** for your use case—complex nested schemas are passed directly to Ollama
3. **Error handling** is appropriate if Ollama rejects the transformed format
4. **Model compatibility**—not all Ollama models support structured output; ensure your target models handle the `format` parameter

The change is designed to be backward compatible, but test thoroughly if you rely on structured output with Ollama.
