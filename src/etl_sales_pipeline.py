import pandas as pd
import logging

logging.basicConfig(level=logging.INFO)

def extract_data(path):
    logging.info("Extracting raw data")
    df = pd.read_csv(path)
    logging.info(f"Loaded {len(df)} rows")
    return df

def transform_data(df):
    logging.info("Transforming data")

    df["date"] = pd.to_datetime(df["date"])
    df = df.dropna()

    summary = (
        df.groupby("country")
        .agg(total_revenue=("revenue", "sum"))
        .sort_values("total_revenue", ascending=False)
        .reset_index()
    )

    logging.info("Transformation complete")
    return summary

def load_data(df, path):
    logging.info("Saving output dataset")
    df.to_csv(path, index=False)

def main():

    raw_data = extract_data("data/raw_sales.csv")
    transformed_data = transform_data(raw_data)
    load_data(transformed_data, "output/country_revenue_summary.csv")
    logging.info("Pipeline completed successfully")

if __name__ == "__main__":
    main()