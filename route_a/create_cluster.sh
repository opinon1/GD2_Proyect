#!/bin/bash

# Configuration
CLUSTER_NAME="gd2-cluster-config-b"
REGION="us-central1"
JOB_FILE="route_a/pyspark_job.py"
ZONE="us-central1-a"
PROJECT_ID="empyrean-box-475801-d2"
BUCKET_NAME="gd2-data-empyrean-box-475801-d2" # CHANGE THIS

# Worker Configuration (Change this for the 2nd experiment)
NUM_WORKERS=3
WORKER_MACHINE_TYPE="n1-standard-2"
MASTER_MACHINE_TYPE="n1-standard-2"

echo "Creating Dataproc Cluster: $CLUSTER_NAME"
echo "Region: $REGION"
echo "Workers: $NUM_WORKERS x $WORKER_MACHINE_TYPE"

gcloud dataproc clusters create $CLUSTER_NAME \
    --region $REGION \
    --zone $ZONE \
    --master-machine-type $MASTER_MACHINE_TYPE \
    --master-boot-disk-size 50 \
    --num-workers $NUM_WORKERS \
    --worker-machine-type $WORKER_MACHINE_TYPE \
    --worker-boot-disk-size 50 \
    --image-version 2.0-debian10 \
    --project $PROJECT_ID

echo "Cluster creation command submitted. Please wait for provisioning..."
