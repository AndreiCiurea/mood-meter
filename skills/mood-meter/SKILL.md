---
name: mood-meter
description: Use when someone asks how often they get mad, angry, upset, frustrated or rude with Claude or their AI agents, or asks for a mood meter or mood widget about their own chats.
---

# Mood meter

Shows how often the person was calm, upset or angry with Claude Code, from the history on their own computer.
Run `scripts/mood.py` from this skill's folder with `python3`. Do not read the history files yourself.

1. `mood.py count` shows how many messages are new and how many Claude calls judging them takes.
2. Tell the person that number, that the calls use their own Claude usage, and that the text of their
   messages goes to Claude to be judged. Wait for their yes.
3. Then do what they asked:

| They want | Run |
|---|---|
| the numbers | `mood.py report` |
| a widget file to share | `mood.py widget mood-widget.html` |
| Fume at the bottom of Claude Code | `mood.py statusline-on`, and start `live` if it is not running (`statusline-off` removes it) |
| why they were upset | `mood.py why` (or the button on the live page) |
| a widget that updates by itself | `mood.py live` in the background (it opens the browser), then give them the printed address |

The first run judges the whole backlog and can take several minutes: run it in the background.
On the live page Fume shows the last 5 messages of the past 30 minutes; the numbers show the long view.
`live` checks every 10 seconds and judges only new messages. It runs until stopped or the computer restarts.

Numbers cover all sessions together, with a list per session. `why` sends the latest upset messages and the
agent's words before them to Claude. Its answer quotes their work, so keep it out of anything shared.

`statusline-on` edits their Claude Code `settings.json`: say so and get a yes first.

To share it, publish the file from `widget`, for example as a Claude artifact. It holds only counts and dates.
A published copy does not update by itself; only the local `live` page does. Publish only when they ask.

History is kept for a limited time (30 days by default), so say which dates the numbers cover.
Labels already judged are kept in `~/.claude/mood-meter/labels.json`, so earlier days stay in the meter.
