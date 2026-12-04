# Can multiple threads make a program faster?

Computing Systems, Mission 3 (Option 2). Compares sequential and threaded execution
for a CPU-bound task (counting primes) and an I/O-bound task (waiting 0.5 s per job).

## Where it ran
Google Colab (remote environment). Timings describe the Colab machine, not my laptop.

## How to run
1. Open https://colab.research.google.com and create a new notebook.
2. Upload `threads_experiment.py` (folder icon on the left, then upload).
3. In a cell, run: `!python threads_experiment.py`
4. Results print on screen and are saved to `results.csv`.

## Settings you can change (top of the file)
JOBS, WORKERS, REPEATS, PRIME_LIMIT, WAIT_SECONDS.

## Files
- `threads_experiment.py` - the program
- `results.csv` - my measured times (added after running)
