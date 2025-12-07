from pyspark.sql import SparkSession
from pyspark.sql.functions import col, month, hour, dayofweek, when
from pyspark.ml.feature import VectorAssembler, StringIndexer
from pyspark.ml.regression import LinearRegression
from pyspark.ml.evaluation import RegressionEvaluator
import time
import sys

def main():
    # Initialize Spark Session
    spark = SparkSession.builder \
        .appName("RouteA_NYCTaxi_Analysis") \
        .getOrCreate()

    # Get GCS bucket/path from arguments or use a default (placeholder)
    if len(sys.argv) > 1:
        input_path = sys.argv[1]
    else:
        # Default public bucket for testing if none provided
        # NOTE: User should ideally provide their own bucket path
        print("No input path provided. Using usage: pyspark_job.py GS_PATH")
        # Example public dataset path for verification (subset)
        # input_path = "gs://nyc-tlc/trip data/yellow_tripdata_2019-01.csv"
        sys.exit(1)

    print(f"Processing data from: {input_path}")

    start_time = time.time()

    # 1. Read Dataset (Parquet)
    # Using 'parquet' format as per Anaconda public dataset
    df = spark.read.parquet(input_path)

    print("Schema Structure:")
    df.printSchema()

    # 2. Data Cleaning & Preprocessing
    # Filter out invalid records (e.g. negative fares, zero passengers)
    # Check if columns exist before filtering to avoid crashing on wrong data
    if "fare_amount" in df.columns:
        df_clean = df.filter((col("fare_amount") > 0))
    else:
        df_clean = df

    if "passenger_count" in df.columns:
        df_clean = df_clean.filter(col("passenger_count") > 0)
    
    if "trip_distance" in df.columns:
        df_clean = df_clean.filter(col("trip_distance") > 0)

    # Drop missing values
    df_clean = df_clean.dropna()

    # 3. Feature Engineering
    # Convert pickup datetime to features
    # Standardize column names based on common NYC Taxi schemas
    time_col = None
    if 'tpep_pickup_datetime' in df_clean.columns:
        time_col = 'tpep_pickup_datetime'
    elif 'lpep_pickup_datetime' in df_clean.columns:
        time_col = 'lpep_pickup_datetime'
    
    if time_col:
        df_feats = df_clean.withColumn("month", month(col(time_col))) \
                        .withColumn("hour", hour(col(time_col))) \
                        .withColumn("day_of_week", dayofweek(col(time_col)))
    else:
        print("Warning: Pickup datetime column not found. Skipping time features.")
        df_feats = df_clean

    # Select Features for Modeling
    # We will use: passenger_count, trip_distance, hour, day_of_week
    # Target: fare_amount
    feature_cols = ["passenger_count", "trip_distance"]
    if "hour" in df_feats.columns:
        feature_cols += ["hour", "day_of_week"]

    print(f"Selected features: {feature_cols}")

    assembler = VectorAssembler(inputCols=feature_cols, outputCol="features")
    final_data = assembler.transform(df_feats)

    # 4. Split Data
    train_data, test_data = final_data.randomSplit([0.8, 0.2], seed=42)

    # 5. Modeling (Linear Regression)
    lr = LinearRegression(labelCol="fare_amount", featuresCol="features")
    
    print("Training Linear Regression Model...")
    lr_model = lr.fit(train_data)

    # 6. Evaluation
    predictions = lr_model.transform(test_data)
    
    evaluator = RegressionEvaluator(labelCol="fare_amount", predictionCol="prediction", metricName="rmse")
    rmse = evaluator.evaluate(predictions)
    
    evaluator_r2 = RegressionEvaluator(labelCol="fare_amount", predictionCol="prediction", metricName="r2")
    r2 = evaluator_r2.evaluate(predictions)

    end_time = time.time()
    duration = end_time - start_time

    # 7. Output Results
    print("="*50)
    print(f"Cluster Execution Time: {duration:.2f} seconds")
    print(f"RMSE: {rmse:.4f}")
    print(f"R2: {r2:.4f}")
    print("="*50)
    
    # 8. Save Predictions for Dashboarding (GCS)
    # Force output to user's bucket to avoid permission errors with public input data
    output_path = "gs://gd2-data-empyrean-box-475801-d2/dashboard_data/predictions"
    
    print(f"Saving predictions to: {output_path}")
    # Coalesce to 1 to get a single file/part for easier handling (warning: slow for TBs of data, fine for GBs)
    predictions.select("passenger_count", "trip_distance", "hour", "day_of_week", "fare_amount", "prediction") \
        .coalesce(1) \
        .write \
        .mode("overwrite") \
        .option("header", "true") \
        .csv(output_path)
    
    # Optional: Save model
    # lr_model.save("gs://YOUR_BUCKET/models/taxi_fare_model")

    spark.stop()

if __name__ == "__main__":
    main()
