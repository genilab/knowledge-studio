---
name: topic-focus
description: Handle Work on topic requests by selecting an existing topic as the default scope for learning in this conversation.
---

# Work on topic

1. Resolve the supplied title or stable ID across the current checkout with the [knowledge schema](../topic-create/docs/knowledge-schema.md) command `resolve --topic`. If the title is ambiguous, show the candidate IDs and paths. If it is missing or the index is unavailable, report the problem. Keep any previous selection until a new one resolves.
2. On success, confirm the title and indexed path in chat. Remember the checkout and stable ID for subsequent learning requests in this conversation. Selecting a topic only changes conversation context.
3. Use the [learning workflow](../info-learn/SKILL.md) when the user supplies a sub-topic and a source. An explicit parent overrides the working topic for that request alone. A new conversation or a different checkout starts without a working topic. If the user asks to clear the working topic, drop the selection in chat. Topic creation, browsing, searching and status keep their own scopes.
