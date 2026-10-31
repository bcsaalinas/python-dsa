# Python DSA Practice

Python data structures and algorithms practice, organized by topic.

---

## Directory structure

```
python-dsa/
├── data-structures/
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
│   ├── search/
│   └── math/
├── basics/
├── exercises/
│   ├── exams/
│   ├── contests/
│   └── general/
├── projects/
│   ├── spell-checker/
│   ├── heap-visualizer/
│   └── maze-game/
└── duplicates/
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
- **search/** — binary search.
- **math/** — `sieve_of_eratosthenes.py`, `lok.py` (prime sieve variant).

### basics/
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

Contains identical copies kept during consolidation. The canonical version of each file lives in its topic folder above; `duplicates/` mirrors the original layout. Can be deleted if the redundant copies are not needed.

---

## Dependencies

Only the two visualizer projects need third-party packages:

```bash
pip install pygame
```

- `projects/heap-visualizer/` — `pygame`
- `projects/maze-game/` — `pygame`

Everything else is standard library + Jupyter notebooks (run with `jupyter notebook` /
VS Code).

---

## How to run

- **Scripts** (most files): `python3 <path/to/file.py>`
- **Notebooks** (`.ipynb`): open in Jupyter / VS Code.
- **Heap visualizer**: `python3 projects/heap-visualizer/main.py` (keys: `I`/`E`/`R`).
- **Maze solver**: `python3 projects/maze-game/maze_visualizer.py laberinto_1.in.txt`.
