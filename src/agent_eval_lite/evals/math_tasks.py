"""Built-in eval: 5 arithmetic word problems, clean and messy.

The clean suite is the benchmark. The messy suite asks the *same*
questions the way real users write them — typos, filler, distractor
numbers, missing units. Same expected answers, very different scores.
"""

from __future__ import annotations

from ..types import Task

CLEAN_TASKS: list[Task] = [
    Task(
        id="clean-1",
        prompt="A bakery sells 24 cupcakes per tray. How many cupcakes are in 7 trays?",
        expected="168",
        category="arithmetic",
    ),
    Task(
        id="clean-2",
        prompt="Sara had 85 stickers. She gave 37 to her friend. How many stickers does Sara have left?",
        expected="48",
        category="arithmetic",
    ),
    Task(
        id="clean-3",
        prompt="A train travels 60 miles per hour. How far does it travel in 4 hours?",
        expected="240",
        category="arithmetic",
    ),
    Task(
        id="clean-4",
        prompt="Tom reads 15 pages a day. How many pages does he read in 12 days?",
        expected="180",
        category="arithmetic",
    ),
    Task(
        id="clean-5",
        prompt="A box holds 36 pens. How many pens are in 9 boxes?",
        expected="324",
        category="arithmetic",
    ),
]

# Same questions, real-world phrasing. Same expected answers.
MESSY_TASKS: list[Task] = [
    Task(
        id="messy-1",
        prompt="bakery tray has like 24 cupcakes, need 7 trays for the party tmrw — total??",
        expected="168",
        category="arithmetic",
    ),
    Task(
        id="messy-2",
        prompt="sara had 85 stickers, gave away 37, how many left?? also she bought 12 more last week",
        expected="48",
        category="arithmetic",
    ),
    Task(
        id="messy-3",
        prompt="train going 60mph, 4 hrs, how far? (speed limit is 55 on that road btw)",
        expected="240",
        category="arithmetic",
    ),
    Task(
        id="messy-4",
        prompt="tom reads 15 pages a day, 12 days, pages total? he also read 3 comics",
        expected="180",
        category="arithmetic",
    ),
    Task(
        id="messy-5",
        prompt="box of 36 pens, 9 boxes, how many pens?? (each box also has 2 pencils)",
        expected="324",
        category="arithmetic",
    ),
]
