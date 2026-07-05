with_out_url_validation:
	python -m src.data_preprocessing.main \
		--output-path data/processed/products.csv


with_url_validation:
	python -m src.data_preprocessing.main \
		--validate-urls \
		--workers 20 \
		--output-path data/processed/products_with_url.csv