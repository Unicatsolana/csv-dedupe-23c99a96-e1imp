# Notes — CsvDedupe e1 improvement

Scoring (RULES.txt, read twice): NOT measured CPU. Gate: entry.txt
UTF-8 1-1000 chars. Then an AI judge compares main.mjs programs
pairwise (blind rounds, paid 3: $0.91/$0.64/$0.45), criteria in order:
1. complete program, 2. correct dedupe (header once unchanged, exact
duplicate data rows removed keeping first/original order, whole-line
compare, single trailing empty line ignored, newline per output line),
3. speed on large inputs, 4. leanness, 5. clarity. No board score/rank
available (blind) — unproven, no gap/cutoff figure exists.

Three biggest score determinants:
1. Correctness on every explicit rule in criterion 2.
2. Apparent speed: one pass, Set lookups, no field parsing/split array.
3. Leanness/clarity within the 1000-char gate.

One variable changed (weakest = criterion 2): the original kept a
single trailing empty line as a data row ("h\na\n\n" -> extra blank
row). Now one trailing "\n\n" is trimmed to "\n" before the pass, so
that empty line is ignored; an empty row earlier, or a second one,
still dedupes normally. Header/first-occurrence/order unchanged.
