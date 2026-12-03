import pandas as pd

from src.data_loader import load_feedback, clean_feedback
from src.classifier import classify_feedback


def main():

    # Step 1: Load and clean customer feedback
    df = load_feedback("data/input/feedback.csv")
    df = clean_feedback(df)

    results = []

    # Step 2: Process each customer record
    for _, row in df.iterrows():

        customer_id = row["customer_id"]
        feedback = row["feedback"]

        print(f"\nProcessing customer {customer_id}...")

        try:
            classification = classify_feedback(feedback)

            # Convert Pydantic object into a dictionary
            result = classification.model_dump()

            # Preserve original customer information
            result["customer_id"] = customer_id
            result["feedback"] = feedback

            results.append(result)

            print(
                f"Completed: {customer_id} | "
                f"{result['sentiment']} | "
                f"{result['category']} | "
                f"{result['priority']}"
            )

        except Exception as error:
            print(f"Failed customer {customer_id}: {error}")

    # Step 3: Convert results into a DataFrame
    if results:

        output_df = pd.DataFrame(results)

        # Step 4: Save results to CSV
        output_path = "data/output/classified_feedback.csv"

        output_df.to_csv(output_path, index=False)

        print(f"\nSuccessfully classified {len(results)} records.")
        print(f"Output saved to: {output_path}")

    else:
        print("\nNo records were successfully classified.")


if __name__ == "__main__":
    main()