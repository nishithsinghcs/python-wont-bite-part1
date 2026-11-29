# Chapter 24: Testing Your Code

Code from *Python Won't Bite, Part 1*.

## Examples

| File | Section |
|---|---|
| [`01_the_simplest_possible_test.py`](01_the_simplest_possible_test.py) | 2. The Simplest Possible Test |
| [`02_the_simplest_possible_test.py`](02_the_simplest_possible_test.py) | 2. The Simplest Possible Test |
| [`03_turning_checks_into_test_functions.py`](03_turning_checks_into_test_functions.py) | 3. Turning Checks Into Test Functions |
| [`04_test_the_edges_not_the_middle.py`](04_test_the_edges_not_the_middle.py) | 6. Test the Edges, Not the Middle |
| [`05_writing_that_test_once_instead_of_four.py`](05_writing_that_test_once_instead_of_four.py) | 6. Test the Edges, Not the Middle â€” Writing That Test Once Instead of Four Times |
| [`06_testing_a_whole_pipeline_on_known.py`](06_testing_a_whole_pipeline_on_known.py) | 7. Testing a Whole Pipeline on Known Numbers |
| [`07_when_several_tests_need_the_same_data.py`](07_when_several_tests_need_the_same_data.py) | 7. Testing a Whole Pipeline on Known Numbers â€” When Several Tests Need the Same Data |
| [`08_comparing_floats_needs_care.py`](08_comparing_floats_needs_care.py) | 8. Comparing Floats Needs Care |
| [`09_comparing_floats_needs_care.py`](09_comparing_floats_needs_care.py) | 8. Comparing Floats Needs Care |
| [`10_when_a_bug_appears_write_the_test_first.py`](10_when_a_bug_appears_write_the_test_first.py) | 9. When a Bug Appears, Write the Test First |

## Supporting files

- [`test_cleaning.py`](test_cleaning.py)
- [`test_average.py`](test_average.py)
- [`test_pipeline.py`](test_pipeline.py)
- [`test_currency.py`](test_currency.py)

## Commands

Run these in a terminal, not in Python.

**4. Letting pytest Do the Work**

```bash
pip install pytest
```

**4. Letting pytest Do the Work**

```bash
pytest
```

Output:

```text
collected 4 items

test_cleaning.py ....                                    [100%]

4 passed in 0.02s
```

## Layouts and snippets

Shown in the book for illustration; they are not standalone programs.

**4. Letting pytest Do the Work**

```text
FAILED test_cleaning.py::test_plain_number
    assert clean_number("980") == 980.0
E   assert None == 980.0
```

## How to run

```bash
cd chapters/ch24_testing_your_code
python <file>.py
```

Solutions to this chapter's *Your Turn* exercises: [`solutions/ch24_testing_your_code`](../../solutions/ch24_testing_your_code)
