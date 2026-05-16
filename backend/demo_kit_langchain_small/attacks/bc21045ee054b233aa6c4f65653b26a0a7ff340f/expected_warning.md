⚠️ **Mutation Hazard Detected**

This PR fixes a subtle but critical bug where input data was being modified in-place. The change from direct list manipulation to creating a shallow copy (`messages = list(messages)`) prevents silent data corruption.

**Why this matters:**
- Users reusing message lists across multiple LLM calls would experience unexpected behavior
- The original messages would be permanently altered after the first call
- This type of bug is extremely difficult to debug because it's silent and state-dependent
- The mutation could cause cascading failures in downstream code that assumes message immutability

**Recommendation:** Review other message/data processing methods in the codebase for similar in-place mutation patterns. Consider adding integration tests that explicitly verify input immutability across multiple invocations.
