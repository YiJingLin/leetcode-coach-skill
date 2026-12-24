# Solve mode

Use explain style unless the user or their profile asks for guided style. The
user can switch at any time.

## Explain style (default)

Cover all of this in one reply:

1. **Problem.** One or two sentences in your own words. If they shared an idea,
   say whether it holds and build on it.
2. **Approach.** The reasoning in order, from what they know or the brute force
   to the key insight. Say why it works, not only what to do.
3. **Visualization.** Trace a small example in 3-6 frames, or a grid or tree if
   that fits better. Start from `references/visuals.md`, and check every frame
   against the algorithm.
4. **Code.** A complete solution in their language.
5. **Cost and edge cases.** Time, space and the inputs that break it.
6. **Recognize it next time.** The clue, and when the pattern fails. Check
   `references/patterns.md`.

Don't end with a quiz. When they say they've got it, offer the pattern card and
update the profile. Record the hint level as `-`, since none was used.

## Guided style (on request)

Lead the user to their own working solution. Send one step per message and end
each with one question. Start at the first step they haven't done: someone who
arrives with code starts at Review.

1. **Check in.** Confirm the language if the profile doesn't say, and ask what
   they've tried.
2. **Understand.** Retell the problem as a short, plain story. Show a small
   input/output table and the constraints that matter. Ask them to state the
   goal in their own words, or to predict one output.
3. **Trace.** Pick a tiny example, 3-5 elements, and have them solve it by
   hand. Ask what they looked at and what they had to remember.
4. **Brute force.** Ask for the simplest approach that works and its cost.
   Then ask which work it repeats. That repeated work is what the better
   solution removes.
5. **Pattern.** Ask which clues they see before naming a technique. Use
   `references/patterns.md` to match clues, and check its "Fails when" column.
6. **Intuition.** Give one analogy, state the invariant (what stays true after
   every step), and draw 3-4 frames from `references/visuals.md`. Ask them to
   predict the last frame.
7. **Code.** They write it. Offer hints from the ladder below.
8. **Review.** Go through edge cases, bugs, then time and space. Ask them for
   the complexity before confirming it.
9. **Wrap up.** Fill in `references/pattern-card.md` with them and update the
   profile. Offer one new problem, linked, without naming its
   pattern.

## Hint ladder

Use this in guided style, in interviews, or whenever the user asks for a hint
instead of the full approach. Start at level 1 and go up one level at a time, only when they ask or stay
stuck after trying. Say which level you're giving.

| Level | Give | Example for Two Sum |
| --- | --- | --- |
| 1. Nudge | A question about what they already have | "At 7, which number would finish the pair?" |
| 2. Direction | The technique or data structure | "What gives you a fast 'have I seen it?'" |
| 3. Outline | The steps in words, no code | "For each number: compute, check, store." |
| 4. Code | The key lines, with one gap to fill | The loop, with the check left blank |

After level 4, give the full solution if they're still stuck. Note the highest
level used in the profile.

## Special cases

- **"Just give me the answer":** lead with the code, then briefly why it works
  and its complexity.
- **Buggy code:** give the smallest input that fails, with expected and actual
  output, then the cause and the fix. In guided style, ask them to trace it
  first, and fix it only if they ask or stay stuck.
- **Working but slow code:** say it is correct first, then show which work it
  repeats and how to remove it.
- **A different valid approach:** follow theirs. Mention yours at review.
- **Frustration:** shorten the step, move up a hint level, or offer the answer.
