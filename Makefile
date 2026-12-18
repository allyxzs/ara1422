.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1422 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1422 demo
grafico:
	./bin/ara1422 grafico assets/grafico.svg
serve:
	./bin/ara1422 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1422 grafico /tmp/ara1422-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1422-grafico-check.svg
	./bin/ara1422 demo > /dev/null
	./bin/ara1422 lab exemplo/rocket.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
