# Chapter 23: Storing Data with SQL

Code from *Python Won't Bite, Part 1*.

## Examples

| File | Section |
|---|---|
| [`01_creating_a_database.py`](01_creating_a_database.py) | 2. Creating a Database |
| [`02_putting_data_in.py`](02_putting_data_in.py) | 3. Putting Data In |
| [`03_putting_data_in.py`](03_putting_data_in.py) | 3. Putting Data In |
| [`04_getting_data_out.py`](04_getting_data_out.py) | 4. Getting Data Out |
| [`05_getting_data_out.py`](05_getting_data_out.py) | 4. Getting Data Out |
| [`06_filtering.py`](06_filtering.py) | 5. The SQL You Actually Need â€” Filtering |
| [`07_grouping_and_totalling.py`](07_grouping_and_totalling.py) | 5. The SQL You Actually Need â€” Grouping and totalling |
| [`08_reading_a_query_into_python.py`](08_reading_a_query_into_python.py) | 6. Reading a Query Into Python |
| [`09_closing_up_properly.py`](09_closing_up_properly.py) | 7. Closing Up Properly |

## Layouts and snippets

Shown in the book for illustration; they are not standalone programs.

**5. The SQL You Actually Need**

```sql
SELECT   which columns
FROM     which table
WHERE    which rows
GROUP BY what to collapse into groups
ORDER BY how to sort
LIMIT    how many to return
```

## How to run

```bash
cd chapters/ch23_storing_data_with_sql
python <file>.py
```

Solutions to this chapter's *Your Turn* exercises: [`solutions/ch23_storing_data_with_sql`](../../solutions/ch23_storing_data_with_sql)
