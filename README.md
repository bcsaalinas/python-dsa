# Python DSA Practice

A single, organized workspace consolidating **all** your Python Data Structures & Algorithms
material in one place, grouped by topic (not by the repo it came from).

Source repos merged in:

- `Python-Data-Structures`
- `Python-Playground`
- `Estructura de Datos`
- `Heap-Visualizer`
- `MazeGame`

> Numeric Methods repos were intentionally left out (kept as their own separate repos).

---

## Directory structure

```
python-dsa/
├── data-structures/   # implementations + problems, one folder per structure
│   ├── arrays/
│   ├── linked-lists/
│   ├── stacks/
│   ├── queues/
│   ├── hash-maps/
│   ├── trees/
│   ├── heaps/
│   └── graphs/
├── algorithms/
│   ├── sorting/
│   └── math/
├── basics/            # Python 101 fundamentals
├── exercises/
│   ├── exams/         # 1st-midterm problems
│   ├── contests/      # Concurso P2 problems
│   └── general/
├── projects/
│   ├── spell-checker/
│   ├── heap-visualizer/
│   └── maze-game/
└── duplicates/        # byte-identical extra copies preserved (see below)
```

---

## What's where

### data-structures/
- **arrays/** — `dynamic_array.py`, `DynamicList.py`, plus array problems:
  `best_time_to_sell`, `closest_to_0`, `merge_strings`, `roman-to-integer`,
  `subsequence`, `substring`.
- **linked-lists/** — `linked-list.py`.
- **stacks/** — `stack.py`, `valid_parenthesis.py`, `parenthesis.py`,
  `polish_notation.py` (reverse Polish notation), `stack-using-queues.py`,
  `text.py`, and the `parenthesis_lab.ipynb` notebook.
- **queues/** — `queue_exercise.py`.
- **hash-maps/** — `hashmap.py`, `test.py`, `hashmaps.ipynb`.
- **trees/** — `BST.ipynb`, `ArbolExample.ipynb`, `arboles.ipynb`.
- **heaps/** — `cola_prioridad.ipynb` (priority queue).
- **graphs/** — `bipartite.py`, `class1.py`, `eulercircuit.py`.

### algorithms/
- **sorting/** — bubble, insertion, merge, quick, selection sort.
- **math/** — `sieve_of_eratosthenes.py`, `lok.py` (prime sieve variant).

### basics/  (Python 101)
- `OddNumber.py`, `palindrome.py`, `reverseString.py`, `sumDigits.py`.

### exercises/
- **exams/** — `anagramas.py`, `origen.py`, `puertoM.py`.
- **contests/** — `codificacionPrima.py`, `equiposLibres.py`.
- **general/** — `two_sum.py`.

### projects/
- **spell-checker/** — `corrector.py`, `test_corrector.py`, `Untitled.ipynb`, `lemario.txt` (word list).
- **heap-visualizer/** — `main.py` + `max_heap.py` (pygame max-heap visualizer, array-based, built without `heapq`).
  - Controls: `I` insert random value, `E` extract max, `R` reset.
  - `python3 max_heap.py` tests the heap; `python3 main.py` runs the visualizer.
- **maze-game/** — `maze_visualizer.py`, `mazevis.py` (BFS/DFS solver) + `laberinto*.in.txt` input mazes.
  - Run: `python3 maze_visualizer.py laberinto_1.in.txt` (omit the filename to use `DEFAULT_FILES`).
  - CLI solver: `python3 mazevis.py` prints BFS/DFS traversals + reconstructed path.
  - Maze format: first line `rows columns`, then `rows` lines of `A` (start), `B` (goal), `1` (floor), `0` (wall).

---

## About `duplicates/`

Your three DSA repos contained many files that are **byte-for-byte identical**
(e.g. the five sorting algorithms, the 1st-midterm and contest problems, `stack.py`,
`hashmap.py`, the tree notebooks, and the spell-checker word list all appear verbatim in
more than one repo). Per your request nothing was deleted, but to keep the practice tree
clean, one canonical copy lives in its topic folder and the identical extras are preserved
under `duplicates/<source-repo>/...`.

**This folder is safe to delete** if you don't want the redundant copies.

---

## Dependencies

Only the two visualizer projects need third-party packages:

```bash
pip install pygame
```

- `projects/heap-visualizer/` — `pygame`
- `projects/maze-game/` — `pygame` (per the original `requirements.txt`)

Everything else is standard library + Jupyter notebooks (run with `jupyter notebook` /
VS Code).

---

## How to run

- **Scripts** (most files): `python3 <path/to/file.py>`
- **Notebooks** (`.ipynb`): open in Jupyter / VS Code.
- **Heap visualizer**: `python3 projects/heap-visualizer/main.py` (keys: `I`/`E`/`R`).
- **Maze solver**: `python3 projects/maze-game/maze_visualizer.py laberinto_1.in.txt`.
