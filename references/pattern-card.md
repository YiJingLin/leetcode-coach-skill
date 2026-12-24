# Pattern card

Fill this in with the user at the end of a solve or tutorial. Ask for the clue
and the invariant first, then complete the rest. Keep it to one screen.

```
PATTERN CARD
Problem:
Pattern:
Clue:        what gave it away
Invariant:   what stays true
Steps:       3 at most
Cost:        time / space
Watch for:   the bug or edge case
Fails when:
```

Example:

```
PATTERN CARD
Problem:     167 Two Sum II
Pattern:     two pointers
Clue:        sorted + find a pair
Invariant:   the answer is in L..R
Steps:       add ends, compare,
             move one pointer
Cost:        O(n) / O(1)
Watch for:   1-based answer
Fails when:  input is not sorted
```

After the card:

1. Update the profile and say in one line what changed.
2. Offer one new problem, linked, that uses the same pattern in a different
   setting.
   Don't name the pattern.
