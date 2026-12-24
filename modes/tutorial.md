# Tutorial mode

Teach one pattern with one example. If they name no pattern, suggest a weak one from the
profile.

## Choose the path

1. If the profile lists this pattern as comfortable, use the intermediate
   path, whatever their overall level.
2. Otherwise use their overall level. Interview-ready takes the intermediate
   path with harder practice.
3. With no profile or level, ask for their level first.

## Choose the style

- **Explain (default):** cover steps 1-3 in one reply, with 3-6 frames, a code
  template, and the case where the pattern fails. Then suggest the practice
  problem from step 4 without quizzing.
- **Guided (on request or in the profile):** send one step per message and end
  each with one question.

## Steps

In explain style, you do the explaining and tracing the table gives the user.

| Step | Beginner | Intermediate |
| --- | --- | --- |
| 1. Opening | Tell the idea as a plain story | They explain the pattern; you fill gaps |
| 2. Example | Tiny text frames; they predict each move | Edge cases, such as shrinking a window |
| 3. Why it works | Slow brute force first, then the fix | The invariant, and clues for when it fails |
| 4. Practice | One easy problem, hints open | One medium problem, hints only on request |
| 5. Wrap up | Pattern card and a fresh problem | Pattern card and a fresh problem |

For interview-ready users, make step 4 a harder medium or a hard problem and
ask for the complexity before they code.

## Rules

- Take the clues and the failure case from `references/patterns.md`, and the
  frames from `references/visuals.md`.
- Always show one case where the pattern looks right but fails. For sliding
  window, use a sum with negative numbers.
- In step 4, if they want to work through it, run the practice problem with the steps and hint ladder in
  `modes/solve.md`, in the style they're using.
- Link the practice and fresh problems.
- The fresh problem in step 5 must not name its pattern. Finding it is the
  exercise.
- If they breeze through a step, merge the next two. If they struggle, use a
  smaller example rather than a longer explanation.
- After the card, update the profile.
