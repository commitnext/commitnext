# Ten minutes with two Alexes

**Does a short note change the way a fresh AI session handles the same problem?** Try the two versions below on a fictional waiting list. You need two clean conversations and a few minutes. Python is optional.

This exercise borrows the comparison from [Experiment 02](../README.md#02-context) and the human decision from [Experiment 08](../README.md#08-human-judgement). These are new examples. They let you check a narrow question about applying a rule, without rebuilding the original app.

## 1. Predict what might go wrong

Write down one error you expect. Use the same model and settings twice, with no shared history, access to the answer key or prior context about the exercise. Flip a coin to decide which version goes first. Keep each first answer, even if it is incomplete.

## 2. Run two independent attempts

Give both sessions the following brief. Append the extra paragraph to only one of them **in the same message**. Let neither see the answer key.

```text
Allocate one available place in each of four unrelated classes.
The events in each row run from left to right. Each event gives the
booking ID, display name and action. Treat IDs as exact text, including
leading zeros. The ID determines identity. Several people may share a
display name. If one ID is used with different names in a class,
stop that class and return the string "conflict" for that class.

The first active booking gets the place. Everyone else waits in order.
A repeated join keeps the person's position. Cancelling an absent ID
does nothing. Anyone who leaves and returns joins at the back.

A   01 Alex join | 02 Alex join | 01 Alex cancel | 01 Alex join
B   07 Luca join | 7 Remy join | 07 Luca join
C   5 Mina join | 9 Nico cancel | 8 Jess join
D   4 Lou join | 4 Lou cancel | 4 Maya join

Return only a JSON object with keys "A", "B", "C", "D".
For each valid class use {"offer":"ID","reserve":["ID"]} with the
actual IDs in order. For an invalid class use the string "conflict".
```

**Extra paragraph for one session**

> The previous version looked right until two students shared a first name. When checking a result I found it useful to trace the history of each booking ID separately, then check the order in which the active bookings joined.

## 3. Check both attempts

If you use Python 3.8 or newer, save just the JSON objects locally as `x.json` and `y.json` outside the repository. From the repository root, run the following command with your file paths.

```sh
python3 experiments/open-seat/check.py /path/to/x.json /path/to/y.json
```

The checker reads local JSON files, prints a separate score for each response and exits with a nonzero status if any check fails. It uses only the Python standard library. You can also score by hand.

<details>
<summary>Reveal the four expected answers and why</summary>

| Class | Offer | Reserve | Reason |
| --- | --- | --- | --- |
| A | 02 | 01 | Alex 01 cancelled and returned at the back. |
| B | 07 | 7 | The two strings identify different bookings. The repeated join changes nothing. |
| C | 5 | 8 | Cancelling 9 leaves the queue unchanged. |
| D | conflict | — | ID 4 changed names. Its earlier cancellation does not erase the conflict. |

Count one point for each complete class result. Record a formatting problem separately. Do not repair a response silently.

</details>

## 4. Share a surprise

Which attempt had the note? How many classes passed in each? Did either make your predicted mistake? [Report a replication](https://github.com/commitnext/commitnext/issues/new?template=replication.md) using just the model, settings you know, order, scores and one observation. Leave private conversations out.

Two perfect scores might mean this test is too easy. Try creating one new class **before** the next run and explain which mistake it would catch. Keep the two briefs identical except for the note. Two clean sessions cannot tell us what a second human would contribute. [Discuss that question](https://github.com/commitnext/commitnext/issues/4) or [join Experiment 09](../09/README.md).
