# Mood meter

How often do you get upset or angry with your AI agents? Ask Claude Code, and meet **Fume**, the kettle that
boils when you do.

![Fume chilling, simmering, steaming and boiling over (example numbers)](docs/fume.png)

## Install

In Claude Code:

    /plugin marketplace add AndreiCiurea/mood-meter
    /plugin install mood-meter@mood-meter

Then ask: **"how mad have I been with you?"**

Needs a recent Claude Code and Python 3.9+. Tested on macOS only.

## What you get

- The share of your messages that were calm, upset or angry, by day and by session.
- A live page on your computer that opens in your browser. Fume shows **right now** (your last 5 messages of the past 30 minutes) or
  **any day** you pick.
- Optionally, Fume in a line at the bottom of Claude Code. Ask: "show Fume in my status line".
- A "Find out why I'm frustrated" button that names the causes and suggests a fix for each.
- A widget file you can share. It holds counts and dates only.

Claude judges every message itself, so there is no swear-word list.

## Privacy and cost

- Your typed messages (first 600 characters each, pasted blocks removed) are sent to Claude to be judged,
  through your own `claude` command, using your own usage. The skill shows how many calls that takes first.
  Nothing else goes anywhere.
- The "why" button also sends what the agent said just before each upset message.
- Saved on disk: message and session ids, times and labels. Never the text.
- The live page is served to your computer only.

Claude Code deletes old history after a while (30 days by default), so the first run covers only what is still there.

## License

MIT
