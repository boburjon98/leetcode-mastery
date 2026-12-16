# leetcode-mastery

Interview-grade LeetCode practice for **Bobur Tukhtamurodov** — pattern-first, tested, production-clean Python.

Not a dump of accepted submissions. Each problem teaches a **reusable pattern**, states **time/space**, and ships with **unit tests**.

## Study method (how to actually raise level)

1. Pick one pattern folder (top → bottom).
2. Read the problem on [LeetCode](https://leetcode.com/problemset/) **before** opening the solution.
3. Time-box 25–40 minutes. If stuck, read only the *Approach* section, then code yourself.
4. Run local tests: `python -m pytest -q`
5. Submit on LeetCode. Log the result in `PROGRESS.md`.
6. Revisit misses after 3 days (spaced repetition).

Target cadence: **2–4 quality problems / day** beats 20 rushed ones.

## Pattern roadmap (NeetCode-style)

| # | Pattern | Why it matters | Status |
|---|---------|----------------|--------|
| 01 | Arrays & Hashing | Frequency maps, prefix ideas | Ready |
| 02 | Two Pointers | Sorted / in-place linear scans | Ready |
| 03 | Sliding Window | Subarray / substring optima | Ready |
| 04 | Stack | Monotonic + parsing | Ready |
| 05 | Binary Search | Halve search space / answers | Ready |
| 06 | Linked List | Pointer surgery | Ready |
| 07 | Trees | DFS / BFS recursion patterns | Ready |
| 08 | Heap | Top-K, streaming | Ready |
| 09 | Backtracking | Subsets / permutations / constraints | Ready |
| 10 | Graphs | BFS / DFS / topo | Ready |
| 11 | 1D DP | Optimal substructure on sequences | Ready |
| 12 | 2D DP | Grid / string alignment | Ready |
| 13 | Contests / recent | Weekly & biweekly accepts + bilingual notes | Ready |

## Repo layout

```text
solutions/<pattern>/<id>-<slug>.py
tests/test_smoke.py
PROGRESS.md
```

Contest / recent accepts live under `solutions/13-contests/` with **Uzbek + English** approach notes in each file docstring.

## Quick start

```bash
python -m venv .venv
# Windows
.\.venv\Scripts\activate
pip install -r requirements.txt
python -m pytest -q
```

## Quality bar for every solution

- One primary approach (optimal or clearly noted trade-off)
- `O(...)` time & space in the docstring
- Named helpers only when they clarify intent
- Edge cases covered by tests where practical
- No copy-paste noise, no unused imports

## Profile

GitHub: [boburjon98](https://github.com/boburjon98) · Site: [tukhtamurodov.uz](https://tukhtamurodov.uz)

## License

MIT
