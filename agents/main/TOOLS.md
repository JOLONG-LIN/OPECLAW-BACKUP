# TOOLS.md - Local Notes

Skills define _how_ tools work. This file is for _your_ specifics — the stuff that's unique to your setup.

## What Goes Here

Things like:

- Camera names and locations
- SSH hosts and aliases
- Preferred voices for TTS
- Speaker/room names
- Device nicknames
- Anything environment-specific

## Examples

```markdown
### Cameras

- living-room → Main area, 180° wide angle
- front-door → Entrance, motion-triggered

### SSH

- home-server → 192.168.1.100, user: admin

### TTS

- Preferred voice: "Nova" (warm, slightly British)
- Default speaker: Kitchen HomePod
```

## Why Separate?

Skills are shared. Your setup is yours. Keeping them apart means you can update skills without losing your notes, and share skills without leaking your infrastructure.

---

## 🤖 Subagent Tools

### sessions_spawn
Spawn a subagent for background/parallel tasks.

**Usage:**
```bash
sessions_spawn "Task description here"
```

**When to use:**
- Research tasks (web search, analysis)
- Long-running operations
- Independent parallel work

### sessions_list
List active/recent sessions.

### sessions_history
Read another session's transcript.

### sessions_send
Send a learning to another session.

---

Add whatever helps you do your job. This is your cheat sheet.
