import fsspec
import pyarrow.parquet as pq

URL = (
    "https://d37ci6vzurychx.cloudfront.net/trip-data/"
    "yellow_tripdata_2024-01.parquet"
)

# Open remote file without saving it locally
with fsspec.open(URL, "rb", block_size=5 * 1024 * 1024) as file:
    parquet_file = pq.ParquetFile(file)

    print("Total rows:", parquet_file.metadata.num_rows)
    print("Total columns:", parquet_file.metadata.num_columns)

    print("\nColumns and data types:")
    print(parquet_file.schema_arrow)