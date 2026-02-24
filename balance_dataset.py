import pandas as pd

def balance_bankrupt_data(input_file, output_file, sample_size=200):
    # Read the CSV file
    df = pd.read_csv(input_file)

    # Check if the column 'Bankrupt?' exists
    if 'Bankrupt?' not in df.columns:
        raise ValueError("The column 'Bankrupt?' is not found in the CSV file.")

    # Filter the classes
    class_1 = df[df['Bankrupt?'] == 1]
    class_0 = df[df['Bankrupt?'] == 0]

    # Sample the desired number of rows (with replacement if not enough rows)
    class_1_sampled = class_1.sample(n=sample_size, replace=len(class_1) < sample_size, random_state=42)
    class_0_sampled = class_0.sample(n=sample_size, replace=len(class_0) < sample_size, random_state=42)

    # Combine the samples and shuffle
    balanced_df = pd.concat([class_1_sampled, class_0_sampled]).sample(frac=1, random_state=42).reset_index(drop=True)

    # Save the balanced dataset to a new CSV file
    balanced_df.to_csv(output_file, index=False)
    print(f"Balanced dataset saved to {output_file}")

if __name__ == "__main__":
    # Automatically balance data.csv and save as balanced_data.csv
    balance_bankrupt_data('data.csv', 'balanced_data.csv')