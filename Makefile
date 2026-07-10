with_out_url_validation:
	python -m src.data_preprocessing.main \
		--data-file-path data/raw/products_asos.csv\
		--read-data-file-type 'csv'\
		--save-data-file-type 'pkl'\
		--output-path data/test/v1.pkl
		


with_url_validation:
	python -m src.data_preprocessing.main \
		--data-file-path data/raw/products_asos.csv\
		--read-data-file-type 'csv'\
		--save-data-file-type 'pkl'\
		--output-path data/test/v2.pkl\
		--validate-urls\
		--workers 20 