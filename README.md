# GITutor Lesson 2 (Debugging): Fix String Concatenation Instead of Addition

## Task
Fix `src/score_total.py` where adding two numeric strings (`"40" + "35"`) concatenates them into `"4035"` instead of integer `75`, causing a `TypeError` when dividing for the average.

## Run Tests Locally
```bash
python -m pip install pytest
python -m pytest -q
```
