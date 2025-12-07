#!/bin/bash

# Configuration
PROJECT_ID=$(gcloud config get-value project)
DATASET_NAME="taxi_predictions_ds"
TABLE_NAME="predictions_table"
GCS_PATH="gs://gd2-data-$PROJECT_ID/dashboard_data/predictions/*.csv"

echo "==================================================="
echo "   Setting up BigQuery Backend for Dashboards"
echo "==================================================="

# 1. Create Dataset
echo "Creating BigQuery Dataset: $DATASET_NAME..."
bq --location=US mk --dataset \
    --default_table_expiration 3600 \
    --description "Predicted Taxi Fares from Spark" \
    $PROJECT_ID:$DATASET_NAME || echo "Dataset already exists."

# 2. Load Data from GCS (CSV) -> BigQuery
echo "Loading data from $GCS_PATH to $DATASET_NAME.$TABLE_NAME..."
# Auto-detect schema is usually fine for simple CSVs like this
bq load \
    --source_format=CSV \
    --autodetect \
    --skip_leading_rows=1 \
    --replace \
    $PROJECT_ID:$DATASET_NAME.$TABLE_NAME \
    $GCS_PATH

echo "==================================================="
echo "   BigQuery Table Ready!"
echo "==================================================="
echo "You can now connect Looker Studio to table:"
echo "-> Project: $PROJECT_ID"
echo "-> Dataset: $DATASET_NAME"
echo "-> Table:   $TABLE_NAME"
