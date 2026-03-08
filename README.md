# Real-Time Data Pipeline

A simple real-time data pipeline project for data engineering that simulates order data generation, stores it in JSON format, and performs streaming analytics.


## Project Overview

This project demonstrates an end-to-end data pipeline workflow:  
1. **Data Generation (Producer):** Continuously generates simulated order data with fields like order ID, product, price, and timestamp.  
2. **Data Storage:** Saves all generated orders into a `Storage` folder in JSON format.  
3. **Streaming Analytics (Pipeline):** Reads the stored data, performs basic analytics, and shows counts per product.  

The pipeline mimics real-world streaming data workflows, making it ideal for portfolio demonstrations.


## Folder Structure

Real_Time_Data_Pipeline/
├── Procedure/ # Contains producer.py (data generator)
├── Pipeline/ # Contains streaming_pipeline.py (analytics)
├── Storage/ # Stores order data automatically
└── README.md # This file


## Features

- Real-time order data generation
- Automatic storage of orders in JSON format
- Streaming analytics to count product orders
- Easy to run; no configuration required
- Works on Mac, Windows, and Linux
- Extensible for additional analytics or cloud integration


## How to Run

1. Clone the repository:

git clone https://github.com/
<your-username>/Real-Time-Data-Pipeline.git
cd Real-Time-Data-Pipeline


2. Run the producer to generate order data:

python3 Procedure/producer.py


- The script continuously generates orders.
- Press `CTRL + C` to stop after 10–15 seconds (or longer for more data).

3. Run the streaming pipeline to analyze orders:

python3 Pipeline/streaming_pipeline.py


- Displays total orders and breakdown per product.

## Notes

- `Storage/orders.json` is created automatically; no manual setup is needed.  
- Recommended: Run the producer for a few seconds to generate data before running the pipeline.  
- Can be extended for advanced analytics, logging, or cloud integration.

