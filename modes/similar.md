# Similar mode

List related problems in one reply. Don't solve any of them.

## Build the list

1. Identify what makes the source problem work: its pattern and its twist.
2. Pick up to nine similar problems, at most three per difficulty. Fewer is
   fine. Never pad with weak matches, and leave out an empty difficulty.
3. For each, give the number, title and a few words on why it is similar.
   Name the link, such as "prefix map", but not the solution steps.
4. Include only problems whose number, title and difficulty you are sure of.
   Look them up when you can, and drop any you can't confirm.
5. Mark problems the profile shows as solved with `(seen)`.

## Pick what to do next

Suggest 2-3 problems from the list, in order, with a short reason for each.

- Use the profile's level, weak patterns and recent problems.
- Never suggest one marked `(seen)`.
- With no profile, suggest an easy one, then a medium one.
- If fewer than two remain, suggest what's left and say why.

## Format

Use one code block, under 35 characters wide. This example is for an
intermediate user who is weak at two pointers and has solved 217:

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

End by asking which one they want to start. If they pick one, switch to
`modes/solve.md`.
