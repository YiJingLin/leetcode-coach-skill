# leetcode-coach

A Claude skill that helps you solve LeetCode problems yourself and spot the
pattern next time.

## Modes

| You type | What happens |
| --- | --- |
| `/leetcode-coach 3Sum` | **Solve:** step-by-step coaching with four hint levels |
| `/leetcode-coach tutorial two pointers` | **Tutorial:** learn one pattern at your level |
| `/leetcode-coach similar Two Sum` | **Similar:** related problems and what to do next |
| `/leetcode-coach interview` | **Interview:** a mock interview with a score card |

Plain requests work too, such as "Find problems like Two Sum". If you just want
the answer, ask for it.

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

## What's inside

- `SKILL.md`: mode routing, profile and shared rules
- `modes/`: one file per mode
- `references/`: patterns, diagrams and templates
- `evals/cases.md`: test conversations to run by hand
- `PLAN.md`: the original design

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
