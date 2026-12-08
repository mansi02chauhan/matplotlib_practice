
import pandas as pd
import matplotlib.pyplot as plt

# Read CSV file
df = pd.read_csv("students.csv")


# 1. Line Plot
def line_plot():

    months = ["Jan", "Feb", "Mar", "Apr", "May"]
    average_marks = [55, 62, 70, 78, 85]

    plt.figure()

    plt.plot(months, average_marks, marker="o")

    plt.title("Monthly Student Performance")
    plt.xlabel("Months")
    plt.ylabel("Average Marks")
    plt.grid(True)

    plt.show()


# 2. Bar Plot
def bar_plot():

    plt.figure()

    plt.bar(df["Name"], df["Marks"])

    plt.title("Student-wise Marks")
    plt.xlabel("Student Name")
    plt.ylabel("Marks")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.show()


# 3. Histogram
def histogram():

    plt.figure()

    plt.hist(
        df["Marks"],
        bins=5,
        edgecolor="black"
    )

    plt.title("Student Marks Distribution")
    plt.xlabel("Marks Range")
    plt.ylabel("Number of Students")

    plt.show()


# 4. Scatter Plot
def scatter_plot():

    plt.figure()

    plt.scatter(
        df["Study_Hours"],
        df["Marks"]
    )

    plt.title("Study Hours vs Marks")
    plt.xlabel("Study Hours")
    plt.ylabel("Marks")
    plt.grid(True)

    plt.show()


# 5. Training Accuracy Graph
def training_accuracy_graph():

    epochs = [1, 2, 3, 4, 5]

    training_accuracy = [60, 70, 80, 88, 95]
    validation_accuracy = [55, 65, 75, 82, 90]

    plt.figure()

    plt.plot(
        epochs,
        training_accuracy,
        marker="o",
        label="Training Accuracy"
    )

    plt.plot(
        epochs,
        validation_accuracy,
        marker="o",
        label="Validation Accuracy"
    )

    plt.title("Model Accuracy")
    plt.xlabel("Epochs")
    plt.ylabel("Accuracy (%)")
    plt.legend()
    plt.grid(True)

    plt.show()


# 6. Training Loss Graph
def training_loss_graph():

    epochs = [1, 2, 3, 4, 5]

    training_loss = [0.9, 0.7, 0.5, 0.3, 0.1]
    validation_loss = [0.95, 0.75, 0.55, 0.4, 0.2]

    plt.figure()

    plt.plot(
        epochs,
        training_loss,
        marker="o",
        label="Training Loss"
    )

    plt.plot(
        epochs,
        validation_loss,
        marker="o",
        label="Validation Loss"
    )

    plt.title("Model Loss")
    plt.xlabel("Epochs")
    plt.ylabel("Loss")
    plt.legend()
    plt.grid(True)

    plt.show()


# 7. Save Graph
def save_graph():

    plt.figure()

    plt.bar(df["Name"], df["Marks"])

    plt.title("Student Performance Report")
    plt.xlabel("Students")
    plt.ylabel("Marks")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("student_report.png", dpi=300)

    plt.close()

    print("Graph saved successfully.")


# Main Menu
while True:

    print("\n===== STUDENT PERFORMANCE SYSTEM =====")
    print("1. Line Plot")
    print("2. Bar Plot")
    print("3. Histogram")
    print("4. Scatter Plot")
    print("5. Training Accuracy Graph")
    print("6. Training Loss Graph")
    print("7. Save Graph")
    print("8. View Student Data")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        line_plot()

    elif choice == "2":
        bar_plot()

    elif choice == "3":
        histogram()

    elif choice == "4":
        scatter_plot()

    elif choice == "5":
        training_accuracy_graph()

    elif choice == "6":
        training_loss_graph()

    elif choice == "7":
        save_graph()

    elif choice == "8":
        print(df.to_string(index=False))

    elif choice == "9":
        print("Thank you!")
        break

    else:
        print("Invalid choice. Try again.")
