.PHONY: install train

install:
	python -m pip install -r requirements.txt

train:
	python src/train.py
