# leetcode-coach

A Claude skill that explains LeetCode problems with diagrams, or coaches you step
by step, so you spot the pattern next time.

## Modes

| You type | What happens |
| --- | --- |
| `/leetcode-coach 3Sum` | **Solve:** the full approach with a visualization, code and complexity |
| `/leetcode-coach tutorial two pointers` | **Tutorial:** learn one pattern at your level |
| `/leetcode-coach similar Two Sum` | **Similar:** related problems and what to do next |
| `/leetcode-coach daily` | **Daily:** today's challenge plus similar problems, with time estimates and checkboxes |
| `/leetcode-coach interview` | **Interview:** a mock interview with a score card |

Plain requests work too, such as "Find problems like Two Sum".

### Prefer to work it out yourself?

Solve and tutorial explain everything in one reply by default. Ask for "guided"
or "step by step" to get one question at a time, with four hint levels. To make
that your default, ask the coach to save it to your profile.

### Daily practice list

On first use, the coach asks if you want this list on a schedule. You can also
say "schedule my daily LeetCode list" later. You choose the time of day, the
minutes for weekdays and weekends, and the most problems per day (up to 5 by
default). Estimates adjust as you record how long problems really take.

- Tick what you finished, press the button and send the message to save it.
- Scheduling needs the Claude desktop app, open on a computer that is awake.
  Without it, type `/leetcode-coach daily` when you want the list.
- It needs Python 3 and curl, and reads problem data from leetcode.com.

## Install

For Claude Code:

```bash
git clone https://github.com/YiJingLin/leetcode-coach-skill.git ~/.claude/skills/leetcode-coach
```

Start a new session, then type `/leetcode-coach`. To update, run `git pull` in
that folder.

## Your profile

On first use, the coach asks where to keep your level, patterns and recent
problems. The default is `~/.leetcode-coach/profile.md` on your computer, and
you can choose not to save one. Your choice is kept in
`~/.leetcode-coach/config`. This repo holds only an empty template.

The daily list keeps its settings and progress in the same folder, in
`daily-config.json` and `daily-log.json`.

## What's inside

- `SKILL.md`: mode routing, profile and shared rules
- `modes/`: one file per mode
- `references/`: patterns, diagrams and templates
- `scripts/daily.py`: fetches, saves and records the daily list
- `evals/cases.md`: test conversations to run by hand
- `PLAN.md`: the original design, where guided coaching was the default

## Limits

- The coach can't keep time in mock interviews, so use your own timer.
- Voice depends on the app you use. Interviews also work fully in text.

## Credits

The text here is original. These MIT-licensed projects inspired some ideas:

- [Algo Sensei](https://github.com/karanb192/algo-sensei): guiding questions and
  text diagrams
- [Cracked](https://github.com/nishant-Tiwari24/cracked), pattern coach skill:
  asking first, pattern cards and transfer problems
- [Interactive LeetCode MCP](https://github.com/SPerekrestova/interactive-leetcode-mcp):
  four-level hints

Not affiliated with LeetCode.

## License

[MIT](LICENSE)
