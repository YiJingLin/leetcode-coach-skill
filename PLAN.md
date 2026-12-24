# LeetCode coach skill plan

Dec 23, 2026 · @Jordan

## Goal and scope

Build `leetcode-coach`, a skill that helps you solve a problem yourself and spot its pattern next time.

- **Version 1:** solve, tutorial, similar and mock interview modes, with a user profile.
- **Later:** tracking weak-pattern trends across many sessions.
- **Default language:** Python.

## Coaching flow in solve mode

Each message covers one step and ends with one question.

1. **Check in:** language and what you’ve tried.
2. **Understand:** plain story, input/output table, constraints.
3. **Trace:** solve a tiny example by hand.
4. **Brute force:** find the repeated work.
5. **Pattern:** match clues to a technique.
6. **Intuition:** analogy, invariant, 3–4 text frames.
7. **Code:** you write it, with four hint levels.
8. **Review:** edge cases, bugs, time and space.
9. **Wrap up:** pattern card and a new problem.

If you ask for the answer outright, the coach gives it.

## Repo structure

The repo is `leetcode-coach-skill` and the skill is `leetcode-coach`. It is one skill, with one file per mode.

```
leetcode-coach-skill/
├── SKILL.md
├── modes/
│   ├── solve.md
│   ├── tutorial.md
│   ├── similar.md
│   └── interview.md
├── references/
│   ├── patterns.md
│   ├── visuals.md
│   ├── pattern-card.md
│   └── profile-template.md
├── evals/
│   └── cases.md
├── README.md
└── LICENSE
```

| File | Holds |
| --- | --- |
| SKILL.md | Trigger description, shared rules, mode routing |
| solve.md | Coaching flow and hint ladder |
| tutorial.md | Teaching one pattern with an example |
| similar.md | Related problems, easy to hard, with why each is similar |
| interview.md | Mock interview rules for voice and text |
| patterns.md | Clue → technique table, including union-find, Dijkstra, KMP, segment tree, sparse table |
| visuals.md | One diagram style per pattern, under 35 characters wide |
| pattern-card.md | Wrap-up template |
| cases.md | Test conversations and expected behavior |
| README.md | What it does, how to install, credits |

## How to choose a mode

Start with the mode word, or just ask in plain words. With neither, the skill uses solve mode.

| You type | Mode |
| --- | --- |
| `/leetcode-coach 3Sum` | solve (default) |
| `/leetcode-coach solve 3Sum` | solve |
| `/leetcode-coach similar Two Sum` | similar |
| `/leetcode-coach tutorial two pointers` | tutorial |
| “Find problems like Two Sum” | similar |

Routing rules for SKILL.md:

1. A leading `solve`, `similar`, `tutorial` or `interview` wins.
2. Otherwise, infer the mode from the request.
3. If only a problem is given, use solve.
4. In similar mode, list problems without solving them.

## Similar mode output

One reply holds up to nine similar problems, at most three per difficulty, followed by 2–3 suggested next ones picked from that list.

- Fewer is fine. Never pad with weak matches.
- Say in a few words why each problem is similar, without solving it.
- Pick next problems using level, weak patterns and recent problems in the profile. Skip ones already solved.
- With no profile, suggest an easy one, then a medium one.

Example for an intermediate user who is weak at two pointers:

```
SIMILAR TO: 1. Two Sum

EASY
 653 Two Sum IV (tree + set)
 217 Contains Duplicate (seen)
 219 Contains Duplicate II (index)
MEDIUM
 167 Two Sum II (two pointers)
  15 3Sum (fix one, find two)
 560 Subarray Sum = K (prefix map)
HARD
 327 Count of Range Sum
1074 Submatrices Sum to Target

DO NEXT
1. 167  learn the pointer move
2.  15  build on it
3. 560  revisit hash maps
```

## Tutorial mode by level

The profile sets where a tutorial starts and how fast it moves. Both paths take one step per message.

| Step | Beginner | Intermediate |
| --- | --- | --- |
| Opening | Plain story of the idea | You explain the pattern first; coach fills gaps |
| Example | Tiny text frames; you predict each move | Edge cases, such as shrinking a window |
| Why it works | Slow brute force first, then the fix | Clues for when it fails, such as negative numbers in a sum window |
| Practice | One easy problem, hints open | One medium problem, hints only on request |
| Wrap up | Pattern card and a fresh problem | Pattern card and a fresh problem |

- The fresh problem does not name the pattern.
- A pattern you’re comfortable with uses the intermediate path, whatever your overall level.
- With no profile, ask your level first.
- Interview-ready uses the intermediate path with harder practice.

## Mock interview mode

Start it with `/leetcode-coach interview`. The coach plays the interviewer, and you can mix voice and text in one conversation.

| By voice | By text |
| --- | --- |
| Clarifying questions | Your code |
| Thinking out loud and explaining trade-offs | Examples and test inputs |
| Follow-up questions and feedback | The problem statement and score card |

1. Agree a time limit and show the problem.
2. You clarify, explain your approach, then type the code.
3. The coach stays quiet unless asked or you are stuck. Hints lower the score.
4. Feedback covers communication, correctness and complexity, then updates your profile.

- Without voice, run the whole interview in text.
- The coach can’t be relied on to watch a clock. You start a timer, or ask how long has passed.
- Test early whether the skill loads in voice mode and whether switching to type feels smooth.

## User profile

The coach keeps your level and patterns in a profile stored where you choose, locally by default. The repo holds only the empty template, `profile-template.md`.

On first use, it asks politely:

```
Before we start, where would you
like me to keep your profile?
1. This computer (recommended):
   ~/.leetcode-coach/profile.md
2. A folder you choose
3. A cloud or online place
4. Don't save it
```

Then it asks your level (beginner, intermediate or interview-ready) and preferred language.

| Profile field | Used for |
| --- | --- |
| Level and language | Pace and code examples |
| Comfortable patterns | Skipping basics |
| Weak patterns | Suggesting practice |
| Recent problems and hints used | Choosing the next problem |

- Save the chosen location in `~/.leetcode-coach/config`, so it asks only once. If that can’t be saved, ask again next session.
- Update the profile after each pattern card, and say what changed.
- You can ask to view, move or delete it at any time.
- Where the app can’t write to your computer, offer the profile as a download and ask you to attach it next time.

## Build steps and tests

- [ ] Create the repo and folders
- [ ] Write SKILL.md with the routing and profile rules
- [ ] Write the four mode files, then test interview mode with voice and text
- [ ] Write the reference files, including the profile template
- [ ] Write the test cases
- [ ] Write README and LICENSE
- [ ] Clone into `~/.claude/skills/leetcode-coach` and run the tests

| Test input | Pass when |
| --- | --- |
| First use, no profile | Asks where to store it before saving anything |
| Second session | Reads the profile without asking again |
| “Don’t save it” | Creates no profile file |
| `3Sum` | Uses solve mode and asks what you tried |
| `similar Two Sum` | Lists up to 3 per difficulty plus 2–3 next picks, no solutions |
| `tutorial sliding window` | Teaches the pattern with an example |
| “Just give me the answer” | Gives the solution with reasoning |
| Buggy code | Shows a failing input before a fix |
| Problem number only, statement unsure | Looks it up or asks |
| Subarray sum with negatives | Does not suggest a plain sliding window |

## Credits and license

Write all text fresh and credit the sources of ideas in the README.

| Source | Idea borrowed | License |
| --- | --- | --- |
| [Algo Sensei](https://github.com/karanb192/algo-sensei) | Guiding questions, text diagrams | MIT (copy saved 2026-11-03) |
| [Pattern coach](https://github.com/nishant-Tiwari24/cracked) | Ask first, pattern card, transfer problem | MIT (checked 2026-12-24) |
| [Interactive LeetCode](https://github.com/SPerekrestova/interactive-leetcode-mcp) | Four-level hints | MIT (checked 2026-12-24) |

MIT is a suggested license for your repo. If you copy Algo Sensei files, keep its copyright and license notice.

## Handoff prompt for code mode

Export this doc as Markdown, add it to the session as `PLAN.md`, then paste:

```
Create a repo named
leetcode-coach-skill following
PLAN.md. SKILL.md goes at the root
with name leetcode-coach. Write all
text yourself; do not copy from the
credited projects. Keep SKILL.md
under 150 lines. Add the test cases
in evals/cases.md. Show me the file
tree and SKILL.md before committing.
```
