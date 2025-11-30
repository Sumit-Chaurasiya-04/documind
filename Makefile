.PHONY: setup run test lint clean

setup:
	pip install -r requirements.txt
	python -c "from app.models import SemanticModel; SemanticModel()"

run:
	streamlit run app/ui.py

test:
	pytest tests/

lint:
	flake8 app tests

clean:
	rm -rf __pycache__
	rm -rf .pytest_cache
	rm -rf app/__pycache__
	rm -rf tests/__pycache__