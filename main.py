from pathlib import Path

sentence = "Before declaring a task done, run the project's tests after your last edit, quote the command and test output, and name anything you could not run or verify."

Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text(sentence, encoding="utf-8")
