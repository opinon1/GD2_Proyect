#!/bin/bash

# Configuration
CLUSTER_NAME="gd2-cluster-config-b"
REGION="us-central1"
JOB_FILE="route_a/pyspark_job.py"

# Argument: Path to your dataset in GCS
DATASET_PATH=$1

if [ -z "$DATASET_PATH" ]; then
    echo "Usage: ./submit_job.sh gs://YOUR_BUCKET/path/to/dataset.csv"
    exit 1
fi

echo "Submitting PySpark job to $CLUSTER_NAME..."
echo "Processing dataset: $DATASET_PATH"

gcloud dataproc jobs submit pyspark $JOB_FILE \
    --cluster=$CLUSTER_NAME \
    --region=$REGION \
    -- $DATASET_PATH

echo "Job submitted. Check Console or output above for progress."
