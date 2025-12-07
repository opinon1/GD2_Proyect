#!/bin/bash
# Copy 20 parts of the NYC Taxi Parquet dataset
# Source: gs://anaconda-public-data/nyc-taxi/nyc.parquet/
# Target: gs://gd2-data-empyrean-box-475801-d2/data/

TARGET_BUCKET="gs://gd2-data-empyrean-box-475801-d2/data/real/"

echo "Starting Data Ingestion to $TARGET_BUCKET..."

# Copy parts 0 to 19 (approx 2.5GB, likely > 32M rows total)
for i in {0..19}
do
   SOURCE="gs://anaconda-public-data/nyc-taxi/nyc.parquet/part.$i.parquet"
   echo "Copying $SOURCE ..."
   gsutil cp $SOURCE $TARGET_BUCKET
done

echo "Data Ingestion Complete."
