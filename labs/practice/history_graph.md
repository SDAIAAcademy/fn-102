# Practice: read a history graph and choose the undo

On paper, with AI off, about 15 minutes. Print this page. It is the practice for the history
graph of the supervised check: for each mistake below, mark on the graph the commit you would
go back to or undo, and write the command you would use and one line on why it is safe.

## The graph

The shared `main` of the loans report at the start of Lab 2.2 (`start/2.2`). The systems administrator, the
membership officer and the circulation officer have all pulled it.

```text
*   439810c Merge pull request 1: the overdue rate
|\
| * 2f43e96 Name the column Overdue rate and say what counts as overdue
| * d2f3c42 Show n/a when a branch had no returns
| * 4bcb551 Add the overdue rate to the report
|/
* 104c65d Revert "Simplify the renewal rate"
* e6904f1 Restore loans_per_member and its report column
* 4f2ed48 Note the monthly schedule in the README
* ce47da9 Simplify the renewal rate
* 2564710 Add a Markdown format to the report
* 9cf934f Tidy the metrics module
* a1a60bd Say where the monthly logs come from
* 02df845 Add a README with the run command
* c8d16cc Add three months of synthetic loan logs
* a3875cb Read the catalogue key from the environment
* 28afd61 Ignore outputs, exports, caches and the .env file
* 8842383 Add the monthly loans report
```

## First, read it

1. Which commit has two parents, and what does it record that the three commits beside it do not?
2. Which commits were made on the branch of pull request 1? Where would you read the review
   comments they answer: in Git, or on the host?
3. `ce47da9` and `104c65d` are both still in the graph. Why is that the right outcome on a
   shared branch?

## Three mistakes

Imagine each one happens today, on top of this graph. They are separate: treat each on its own.

**Mistake A.** The head of branch services reports that the Markdown format of `2564710` prints its columns in the wrong
order, and asks for that change to be taken out until the membership officer fixes it. Everything after it must stay.

**Mistake B.** The circulation officer pushes one more commit to `main`. It adds a troubleshooting section to the
README, which the head of branch services wants to keep, and by accident deletes the paragraph on where the monthly logs
come from, written in `a1a60bd` and still there at `439810c`.

**Mistake C.** A minute ago, on your own laptop, you committed on top of `439810c` with a
half-finished file staged by mistake. You have not pushed.

For each, fill one row:

| Mistake | Commit to mark on the graph | Command | Why it is safe |
|---|---|---|---|
| A | | | |
| B | | | |
| C | | | |
