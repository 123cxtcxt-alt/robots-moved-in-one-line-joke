from pathlib import Path
joke = "My robot vacuum marked me as a temporary obstacle, which is a bold thing to say to the only person on the lease."
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(joke, encoding="utf-8")



