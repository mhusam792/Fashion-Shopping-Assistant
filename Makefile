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


build_vector_db:
	python -m src.ecommerce_assistant.vectorstore.main \
		--device 'cuda'\
		--data-file-path data/processed/final_curated_data.pkl \
		--data-file-type 'pkl' \
		--persist-directory data/vector_db \
		--batch-size 1000 \
		--overwrite
		