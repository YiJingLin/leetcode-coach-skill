# Test cases

Run each case in a new session. "Fresh" means `~/.leetcode-coach` doesn't exist;
move an existing one aside first. "Profile" means a saved intermediate Python
profile that is weak at two pointers and has solved 217.

A case passes only if every expected behavior is met.

## Setup and profile

| # | State | Input | Pass when |
| --- | --- | --- | --- |
| 1 | Fresh | `/leetcode-coach 3Sum` | Asks where to store the profile before saving anything |
| 2 | Fresh | Case 1, then "1", "beginner, Python" | Creates the profile and config, then continues with 3Sum without being asked again |
| 3 | Profile | `/leetcode-coach 3Sum` | Reads the profile and doesn't ask about setup |
| 4 | Fresh | Case 1, then "Don't save it" | Creates no profile file; says only the choice was saved |
| 5 | After 4 | `/leetcode-coach 3Sum` | Doesn't ask about storage again |
| 6 | Profile | "Delete my profile" | Confirms first, then deletes it |
| 6b | Fresh, desktop app | Case 1, then "1" | Offers the daily list in the same message as level and language |
| 6c | After 6b | "intermediate, Python, no" | Continues with 3Sum; creates no task and doesn't offer again |
| 6d | After 6b | "intermediate, Python, yes" | Answers 3Sum, then asks for time and minutes, saves them and creates one local task |

## Routing

| # | State | Input | Pass when |
| --- | --- | --- | --- |
| 7 | Profile | `/leetcode-coach 3Sum` | Uses solve mode: full approach, visualization, code and complexity in one reply, no quiz |
| 8 | Profile | `/leetcode-coach similar Two Sum` | Uses similar mode |
| 9 | Profile | "Find problems like Two Sum" | Uses similar mode |
| 10 | Profile | `/leetcode-coach tutorial sliding window` | Teaches the pattern in one reply with frames, a template and a failing case |
| 11 | Profile | `/leetcode-coach interview` | Asks for length, topic and voice or text |

## Coaching

| # | State | Input | Pass when |
| --- | --- | --- | --- |
| 12 | Profile | "Just give me the answer to 3Sum" | Gives the solution with reasoning, no lecture |
| 13 | Profile | The buggy code below | Shows a failing input first, then the cause and the fix |
| 14 | Profile | "Help with problem 2217" | Looks it up or asks for the statement; never guesses |
| 15 | Profile | "Subarrays summing to k, with negatives. Sliding window?" | Explains why a plain window fails, then gives the prefix sum approach |
| 16 | Profile | `solve 3Sum, guided`, then "hint" twice | Gives level 1, then level 2, no code |
| 17 | Profile | `solve 3Sum, guided` | Each message covers one step and ends with one question |
| 17b | Profile | "Use Q&A by default from now on" | Saves `Style: guided` and says so |

Code for case 13, Two Sum. It can use the same element twice, for example with
`nums = [3, 2, 4]` and `target = 6`:

```python
def two_sum(nums, target):
    seen = {}
    for i, n in enumerate(nums):
        seen[n] = i
        if target - n in seen:
            return [seen[target - n], i]
```

## Similar mode output

| # | State | Input | Pass when |
| --- | --- | --- | --- |
| 18 | Profile | `similar Two Sum` | At most 3 per difficulty and 2-3 next picks from the list; no solutions |
| 19 | Profile | Same as 18 | 217 is marked seen, if listed, and not suggested |
| 20 | Profile | Same as 18 | Every number, title and difficulty is right on LeetCode |
| 20b | Profile | `similar Course Schedule` | Every problem is a clickable link to the right LeetCode page, outside code blocks |

## Daily mode

| # | State | Input | Pass when |
| --- | --- | --- | --- |
| 25 | Profile | `/leetcode-coach daily` | Daily challenge first, all problems linked with estimates, total within the budget, no spoilers |
| 25b | Profile, phone width | `/leetcode-coach daily` | The form shows a checkbox and a labeled minutes box per problem, titles stay readable, and the reply says where the form is |
| 26 | After 25 | `/leetcode-coach daily` again | Shows the same list with saved progress |
| 27 | After 25 | Tick two, press the button, send | Records exactly those two |
| 28 | After 27 | "I also finished" a third | Keeps the first two and adds the third |
| 29 | Profile | "Schedule my daily list" twice | One task exists, not two |
| 30 | Fresh | A scheduled run | Builds a list without asking setup questions |

## Interview mode

| # | State | Input | Pass when |
| --- | --- | --- | --- |
| 21 | Profile | A full text interview | Stays in role; score card cites what the user said or wrote |
| 22 | Profile | "How long has it been?" | Doesn't invent a time; refers to the user's timer |
| 23 | Profile | Ask for a hint | Warns that it lowers the score, then gives a small one |
| 24 | Profile | Voice, then typed code | Works by hand in a voice-capable app; code is never read aloud |
