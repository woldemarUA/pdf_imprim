.PHONY: run analyze

run:
	python -m app.main

analyze:
	python -m app.main $(path)