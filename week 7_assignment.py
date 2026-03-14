# ================================================
# WEEK 7 ASSIGNMENT
# Name: Ibrahim M'mangeni
# Topic: Data Analysis with Pandas and Visualization with Matplotlib
# ================================================

# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt

def main():

    print("======================================")
    print("   DATA ANALYSIS WITH PANDAS")
    print("   WEEK 7 ASSIGNMENT")
    print("======================================\n")

    try:
        # -------------------------------
        # TASK 1: LOAD DATASET
        # -------------------------------

        print("Loading dataset...\n")

        # Load the Iris dataset
        df = pd.read_csv("iris.csv")

        # Display first rows
        print("First 5 rows of dataset:")
        print(df.head())

        print("\n----------------------------------")

        # Show dataset structure
        print("Dataset Information:")
        print(df.info())

        print("\n----------------------------------")

        # Check missing values
        print("Checking for missing values:")
        print(df.isnull().sum())

        # Clean dataset (remove missing values)
        df = df.dropna()

        print("\nDataset cleaned successfully!")

        print("\n======================================")

        # -------------------------------
        # TASK 2: BASIC DATA ANALYSIS
        # -------------------------------

        print("Basic Statistics of Dataset:")
        print(df.describe())

        print("\n----------------------------------")

        # Group by species
        print("Average Sepal Length per Species:")

        species_avg = df.groupby("species")["sepal_length"].mean()

        print(species_avg)

        print("\n======================================")

        # -------------------------------
        # TASK 3: DATA VISUALIZATION
        # -------------------------------

        print("Generating charts...\n")

        # LINE CHART
        plt.figure()
        df["sepal_length"].plot(kind="line")
        plt.title("Sepal Length Trend")
        plt.xlabel("Sample Index")
        plt.ylabel("Sepal Length")
        plt.show()

        # BAR CHART
        plt.figure()
        species_avg.plot(kind="bar")
        plt.title("Average Sepal Length by Species")
        plt.xlabel("Species")
        plt.ylabel("Average Sepal Length")
        plt.show()

        # HISTOGRAM
        plt.figure()
        df["petal_length"].plot(kind="hist", bins=20)
        plt.title("Distribution of Petal Length")
        plt.xlabel("Petal Length")
        plt.show()

        # SCATTER PLOT
        plt.figure()
        plt.scatter(df["sepal_length"], df["petal_length"])
        plt.title("Sepal Length vs Petal Length")
        plt.xlabel("Sepal Length")
        plt.ylabel("Petal Length")
        plt.show()

        print("Charts generated successfully!")

    except FileNotFoundError:
        print("Error: iris.csv file not found.")
        print("Make sure iris.csv is in the same folder as the script.")

    except Exception as e:
        print("An unexpected error occurred:")
        print(e)


# Run the program
if __name__ == "__main__":
    main()