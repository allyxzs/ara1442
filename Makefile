.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1442 demo
grafico:
	./bin/ara1442 grafico assets/grafico.svg
serve:
	./bin/ara1442 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1442 grafico /tmp/ara1442-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1442-grafico-check.svg
	./bin/ara1442 demo > /dev/null
	./bin/ara1442 calc exemplo/linha.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
