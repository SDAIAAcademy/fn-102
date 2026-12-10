# Practice: read a history graph and choose the undo

On paper, with AI off, about 15 minutes. Print this page. It is the practice for the history
graph of the supervised check: for each mistake below, mark on the graph the commit you would
go back to or undo, and write the command you would use and one line on why it is safe.

## The graph

The shared `main` of the loans report at the start of Lab 2.2 (`start/2.2`). The systems administrator, the
membership officer and the circulation officer have all pulled it.

```text
*   2ee4598 Merge pull request 1: the overdue rate
|\
| * c8210ac Name the column Overdue rate and say what counts as overdue
| * fab8817 Show n/a when a branch had no returns
| * 3b3e3e7 Add the overdue rate to the report
|/
* 8cac2a0 Revert "Simplify the renewal rate"
* 13b15d9 Restore loans_per_member and its report column
* c755138 Note the monthly schedule in the README
* b99f2d3 Simplify the renewal rate
* f593423 Add a Markdown format to the report
* 0b35a88 Tidy the metrics module
* cb1c5ae Say where the monthly logs come from
* eeedb4f Add a README with the run command
* 6615601 Add three months of synthetic loan logs
* 92c3145 Read the catalogue key from the environment
* 8b36430 Ignore outputs, exports, caches and the .env file
* 9d95dd6 Add the monthly loans report
```

## First, read it

1. Which commit has two parents, and what does it record that the three commits beside it do not?
2. Which commits were made on the branch of pull request 1? Where would you read the review
   comments they answer: in Git, or on the host?
3. `b99f2d3` and `8cac2a0` are both still in the graph. Why is that the right outcome on a
   shared branch?

## Three mistakes

Imagine each one happens today, on top of this graph. They are separate: treat each on its own.

**Mistake A.** The head of branch services reports that the Markdown format of `f593423` prints its columns in the wrong
order, and asks for that change to be taken out until the membership officer fixes it. Everything after it must stay.

**Mistake B.** The circulation officer pushes one more commit to `main`. It adds a troubleshooting section to the
README, which the head of branch services wants to keep, and by accident deletes the paragraph on where the monthly logs
come from, written in `cb1c5ae` and still there at `2ee4598`.

**Mistake C.** A minute ago, on your own laptop, you committed on top of `2ee4598` with a
half-finished file staged by mistake. You have not pushed.

For each, fill one row:

| Mistake | Commit to mark on the graph | Command | Why it is safe |
|---|---|---|---|
| A | | | |
| B | | | |
| C | | | |
