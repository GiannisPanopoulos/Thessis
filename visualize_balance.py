import pandas as pd
import matplotlib.pyplot as plt
import os
import re

def sanitize_filename(name):
    # Remove or replace characters that are invalid in file paths
    return re.sub(r'[<>:"/\\\\|?*]', '_', name)

def visualize_features(input_file, output_dir='plots'):
    # Load the CSV file
    df = pd.read_csv(input_file)

    # Verify required column exists
    if 'Bankrupt?' not in df.columns:
        raise ValueError("The dataset must contain a 'Bankrupt?' column.")

    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    # Exclude the target column
    features = [col for col in df.columns if col != 'Bankrupt?']

    # Generate and save plots for each feature
    for feature in features:
        plt.figure()
        df.boxplot(column=feature, by='Bankrupt?')
        plt.title(f"{feature} by Bankrupt?")
        plt.suptitle('')
        plt.xlabel("Bankrupt?")
        plt.ylabel(feature)

        sanitized_feature = sanitize_filename(feature)
        output_path = os.path.join(output_dir, f"{sanitized_feature}_boxplot.png")
        plt.savefig(output_path)
        plt.close()
        print(f"Saved: {output_path}")

    print("\nAll feature plots saved successfully!")

if __name__ == "__main__":
    visualize_features('balanced_data.csv')

