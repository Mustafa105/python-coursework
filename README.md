# Python Lab: Introduction to Coding and Data Management

My exercises from the elective "Lab: Introduction to Coding and Data Management" in my Master's at Università degli Studi di Milano
(2026). It goes from the basics to NumPy, plots and a small finance exercise.

All the code is in [`python_lab.py`](python_lab.py), one section per lecture.

The most interesting parts:

- **Lecture 8, option pricing:** the price of a call option on a log-normal stock price, done in
  two ways: numerical integration (`scipy.integrate.quad`) and a Monte Carlo simulation with
  10 million prices. Getting the same answer both ways is the check.
- **Lecture 6, NumPy:** finding the largest eigenvalue of a matrix by repeating "multiply and
  normalise" 100 times (power iteration).
- **Lecture 7, plotting:** a family of damped cosine curves with matplotlib.
- **Lectures 1-5:** basics: variables, strings, lists and tuples, functions, a small library
  system with dictionaries.

## Run

```
pip install numpy matplotlib scipy
python python_lab.py
```

Lecture 2 asks you to type a number of seconds (`input`), and the plots open in a window.
