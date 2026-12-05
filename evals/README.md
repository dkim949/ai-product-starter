Golden examples and the eval runner live here.

`golden.jsonl` is a synthetic set: one JSON object per line, with `id`, `input`, and `expected`. Replace the rows with examples you are allowed to store.

`run_eval.py` loads that file and stops. Wire it to your model and write the score into the README when you have one.
