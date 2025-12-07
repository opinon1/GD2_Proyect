
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

OUTPUT_DIR = "route_a"
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

DATA_FILE = "fake_taxi_data.csv"

def generate_regression_chart():
    print(f"Reading {DATA_FILE}...")
    try:
        # Read a sample of the data for plotting
        df = pd.read_csv(DATA_FILE)
        
        # Filter reasonable values for a clean chart
        df = df[(df['trip_distance'] > 0) & (df['trip_distance'] < 50)]
        df = df[(df['fare_amount'] > 0) & (df['fare_amount'] < 200)]
        
        # Take a random sample if too big
        if len(df) > 1000:
            df = df.sample(1000, random_state=42)
            
        x = df['trip_distance']
        y = df['fare_amount']
        
        # Calculate Linear Regression Line (y = mx + b)
        m, b = np.polyfit(x, y, 1)
        
        # Create Plot
        plt.figure(figsize=(8, 6))
        plt.scatter(x, y, color='#2196F3', alpha=0.5, label='Actual Data (Sample)', s=20)
        plt.plot(x, m*x + b, color='#F44336', linewidth=2, label=f'Regression Line (y={m:.2f}x + {b:.2f})')
        
        plt.title('Linear Regression Model Fit: Distance vs Fare')
        plt.xlabel('Trip Distance (miles)')
        plt.ylabel('Fare Amount ($)')
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.5)
        
        output_path = f"{OUTPUT_DIR}/regression_chart.png"
        plt.savefig(output_path, dpi=100)
        plt.close()
        print(f"Regression chart saved to {output_path}")
        
    except Exception as e:
        print(f"Error generating regression chart: {e}")

if __name__ == "__main__":
    generate_regression_chart()
