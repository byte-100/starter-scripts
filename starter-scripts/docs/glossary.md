### Dictionary / Glossary Terms for Script #1
* **DataFrame:** A 2D labeled table (rows and columns), similar to a SQL table or spreadsheet sheet.
* **GroupBy (`groupby`):** A split-apply-combine operation that buckets rows sharing a key (here, `member`) before computing metrics.
* **Aggregation (`agg`):** Collapsing multiple rows in a group into single summary values (`sum`, `count`, `mean`).
* **`as_index=False`:** Keeps the grouping column (`member`) as a normal column instead of moving it into the row index, making exports and sorting cleaner.
* **Deterministic sorting (`sort_values`):** Orders output consistently; note that ties in `total_hours` keep their relative order unless you add a tie-breaker column.