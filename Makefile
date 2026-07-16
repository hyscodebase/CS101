.PHONY: check full clean

check:
	python3 scripts/evaluate_project.py

full:
	python3 scripts/evaluate_project.py --full

clean:
	find practice -type d -name build -prune -exec rm -rf {} +
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
