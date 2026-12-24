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

Use markdown lists, not a code block, so every problem is a link. Follow the
link rules in `SKILL.md`. This example is for an intermediate user who is weak
at two pointers and has solved 217:

> **Similar to [1. Two Sum](https://leetcode.com/problems/two-sum/)**
>
> **Easy**
> - [653. Two Sum IV](https://leetcode.com/problems/two-sum-iv-input-is-a-bst/): tree + set
> - [217. Contains Duplicate](https://leetcode.com/problems/contains-duplicate/) (seen)
> - [219. Contains Duplicate II](https://leetcode.com/problems/contains-duplicate-ii/): compare indexes
>
> **Medium**
> - [167. Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/): two pointers
> - [15. 3Sum](https://leetcode.com/problems/3sum/): fix one, find two
> - [560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/): prefix map
>
> **Hard**
> - [327. Count of Range Sum](https://leetcode.com/problems/count-of-range-sum/): prefix sums in a range
> - [1074. Submatrices That Sum to Target](https://leetcode.com/problems/number-of-submatrices-that-sum-to-target/): 560 in 2D
>
> **Do next**
> 1. [167](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/): learn the pointer move
> 2. [15](https://leetcode.com/problems/3sum/): build on it
> 3. [560](https://leetcode.com/problems/subarray-sum-equals-k/): revisit hash maps

End by asking which one they want to start. If they pick one, switch to
`modes/solve.md`.
