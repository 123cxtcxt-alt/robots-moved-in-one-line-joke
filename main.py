from pathlib import Path
joke = "My robot vacuum marked me as a temporary obstacle, which is a bold thing to say to the only person on the lease."
Path("/output/entry.txt").write_text(joke, encoding="utf-8")



