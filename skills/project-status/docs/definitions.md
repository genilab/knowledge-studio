# project-status Definitions

## Purpose

Orient the user at the start of a project session.

## Operation

Read both project indexes and return their status in chat.

## Requirements

- **Format:** Give a concise summary with topic, report and skill counts.
- **Guidelines:** Preserve project files and treat an unavailable index as a problem.
- **Structure:** Read the knowledge index and skills catalog in the target checkout.
- **Operation:** R22. Handle a direct status request or an opening without a task. Ask which idea, question, or paper to start with when both indexes are empty. Identify each unavailable path and summarize the readable inventory.
- **Operation:** R6. Count all JSON topic and report entries independently of the Markdown skills catalog.
