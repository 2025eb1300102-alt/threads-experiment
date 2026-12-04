# Can Multiple Threads Make a Program Faster?

**Computing Systems**  
**Student:** Nageswaarr Mamidi

## 1. Project Overview

This project investigates whether using multiple threads makes a program faster.

It compares sequential execution with threaded execution for two types of workloads:

- **CPU-bound:** Counting prime numbers below 150,000.
- **I/O-bound:** Waiting for 0.5 seconds per job, similar to waiting for a network response.

The experiment uses four jobs and four worker threads.

## 2. Execution Environment

The experiment was performed in **Google Colab**, a remote cloud environment.

- Operating system: Linux
- Python version: 3.13.18
- CPUs visible to Python: 2
- Global Interpreter Lock (GIL): Enabled

**Important:** The timing results describe the Google Colab environment, not my personal laptop.

## 3. How to Run the Program

1. Open [Google Colab](https://colab.research.google.com/).
2. Create a new notebook.
3. Upload `threads_experiment_v2.py` using the Files panel.
4. Open a code cell and run:

   ```python
   !python threads_experiment_v2.py
   ```

5. The program displays the execution times, median times and speedups.
6. It also creates `results.csv`, containing the individual run measurements.

## 4. Project Files

| File | Description |
|---|---|
| `threads_experiment_v2.py` | Final version. Alternates sequential and threaded runs, repeats the experiment 7 times and checks GIL status. |
| `threads_experiment.py` | First version. Runs sequential tests followed by threaded tests, with 3 repeats. |
| `results.csv` | Recorded measurements from my Version 2 Colab run. |

## 5. Results Summary

Version 2 results (median execution times):

| Task | Sequential | Threaded | Speedup |
|---|---:|---:|---:|
| I/O-bound (waiting) | 2.001 s | 0.502 s | 3.98x |
| CPU-bound (prime counting) | 1.191 s | 1.221 s | 0.97x |

### What the Results Show

- **I/O-bound task:** Threads improved performance because the four waiting operations could overlap.
- **CPU-bound task:** Threads did not improve performance. The threaded version was slightly slower, consistent with the GIL limiting parallel execution of Python code.

The results are from my own runs in Google Colab. Timings may vary because Colab is a shared environment.

## 6. Settings You Can Change

The following constants are defined near the top of `threads_experiment_v2.py`:

- `JOBS` – number of jobs.
- `WORKERS` – number of worker threads.
- `REPEATS` – number of repeated measurements.
- `PRIME_LIMIT` – upper limit for prime counting.
- `WAIT_SECONDS` – waiting time for each I/O-bound job.

Changing these settings will produce different results.

## 7. AI Use

Google Gemini was used only as a support tool during this project. It helped me understand concepts, clarify instructions and get guidance while working on the experiment.

I personally ran both programs in Google Colab, checked the outputs and used my own measurements in `results.csv`.

Further details about AI assistance, verification and corrections are provided in the AI-use record in my assignment report.
