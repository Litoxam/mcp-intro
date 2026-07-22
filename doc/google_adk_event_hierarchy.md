# Google ADK – Hierarchy of `event`, `content`, and `part`

## Overview

```text
Runner
   │
   └── event
         │
         ├── is_final_response()
         ├── content
         │      │
         │      ├── role
         │      └── parts
         │             │
         │             ├── part
         │             │     └── text
         │             ├── part
         │             │     └── text
         │             └── part
         │                   └── text
         └── ...
```

---

## 1. Runner

The **Runner** executes the agent and produces a sequence of `event` objects.

```python
async for event in runner.run_async(...):
    ...
```

Each iteration returns a new `event`.

---

## 2. Event

An **event** represents one step of the agent's execution.

An event may correspond to:

- a tool call (MCP)
- a tool result
- the agent's final response

Example:

```python
event.is_final_response()
```

Returns:

- `True` → this is the final response.
- `False` → this is an intermediate event.

---

## 3. Content

Each `event` may contain a `content` object.

```python
event.content
```

The `content` object contains information such as:

```python
content.role
content.parts
```

The `role` usually indicates who produced the message (`user`, `model`, etc.).

---

## 4. Parts

`parts` is a **list** of message fragments.

```python
event.content.parts
```

Example:

```python
[
    Part(...),
    Part(...),
    Part(...)
]
```

You iterate through them with:

```python
for part in event.content.parts:
    ...
```

---

## 5. Part

A **part** represents one fragment of the message.

For this project, the most important attribute is:

```python
part.text
```

Example:

```python
Part(
    text="HTTP status codes describe the result of an HTTP request."
)
```

---

# Complete Example

```python
response = ""

async for event in runner.run_async(
    user_id=USER_ID,
    session_id=SESSION_ID,
    new_message=user_message,
):
    if event.is_final_response():
        for part in event.content.parts:
            if part.text:
                response += part.text
```

Execution flow:

1. The `Runner` produces an `event`.
2. `is_final_response()` checks whether it is the final response.
3. The program accesses `event.content`.
4. It iterates through `content.parts`.
5. It concatenates each `part.text` to rebuild the complete response.

---

# Summary

```text
Runner
    ↓
event
    ↓
content
    ↓
parts (list)
    ↓
part
    ↓
text
```

## Key Takeaways

| Object | Purpose |
|---------|---------|
| **Runner** | Executes the agent |
| **Event** | Represents one step of the execution |
| **Content** | Contains the message |
| **Parts** | A list of message fragments |
| **Part** | A single message fragment |
| **text** | The text contained in a fragment |

---

## One-Sentence Summary

> **The Runner produces `event` objects. Each `event` may contain a `content` object. The `content` object contains a list of `parts`, and each `part` contains the actual `text`.**