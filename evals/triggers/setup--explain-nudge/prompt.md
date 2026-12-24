---
name: setup--explain-nudge
description: A question about what the nudge does must not start the setup skill, which changes it.
tags: [trigger, setup]
plugins: ["../../.."]
max_turns: 8
timeout_seconds: 180
allowed_tools: [Read, Glob, Grep, Skill]
---

Can you explain what plainspoken's writing nudge does and whether I'd want it?
