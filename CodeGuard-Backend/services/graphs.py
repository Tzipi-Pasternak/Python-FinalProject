import matplotlib.pyplot as plt
import os
import uuid
from collections import Counter

GRAPH_DIR = "generated_graphs"
os.makedirs(GRAPH_DIR, exist_ok=True)


def generate_function_length_histogram(functions, filename):
    lengths = [f["length"] for f in functions]
    plt.figure(figsize=(8, 5))
    plt.hist(lengths, bins=[0, 5, 10, 15, 20, 25, 30, 40, 50], edgecolor='black', color='skyblue')
    plt.xlabel("Number of rows in the function")
    plt.ylabel("Number of functions")
    plt.title(f"Distribution of function lengths in file {filename}")
    plt.tight_layout()

    filename = f"{uuid.uuid4()}.png"
    graph_path = os.path.join(GRAPH_DIR, filename)
    plt.savefig(graph_path)
    plt.close()

    return filename  # מחזירים רק את שם הקובץ


def generate_issues_pie_chart(issues: list[str], filename: str):
    counter = Counter()

    for issue in issues:
        if "docstring" in issue:
            counter["Missing docstring"] += 1
        elif "longer than 20" in issue:
            counter["Long function"] += 1
        elif "unUsed" in issue:
            counter["Unused variable"] += 1
        elif "Hebrew" in issue:
            counter["Hebrew variable name"] += 1
        elif "Longer than 200" in issue:
            counter["File too long"] += 1
        else:
            counter["Other"] += 1

    labels = list(counter.keys())
    values = list(counter.values())

    plt.figure(figsize=(6, 6))
    plt.pie(values, labels=labels, autopct='%1.1f%%', startangle=140)
    plt.title(f"Issues by Type in {filename}")
    plt.tight_layout()

    filename = f"{uuid.uuid4()}_pie.png"
    path = os.path.join(GRAPH_DIR, filename)
    plt.savefig(path)
    plt.close()
    return filename


def generate_issues_per_file_bar_chart(file_issues: dict):
    filenames = list(file_issues.keys())
    counts = [len(file_issues[f]) for f in filenames]

    plt.figure(figsize=(10, 5))
    plt.bar(filenames, counts, color='coral')
    plt.xlabel("Filename")
    plt.ylabel("Number of Issues")
    plt.title("Issues per File")
    plt.xticks(rotation=45)
    plt.tight_layout()

    filename = f"{uuid.uuid4()}_bar.png"
    path = os.path.join(GRAPH_DIR, filename)
    plt.savefig(path)
    plt.close()
    return filename


def generate_issues_over_time_chart(data: list[tuple[str, int]]):
    dates = [item[0] for item in data]
    counts = [item[1] for item in data]

    plt.figure(figsize=(10, 5))
    plt.plot(dates, counts, marker='o', linestyle='-', color='blue')
    plt.xlabel("Date")
    plt.ylabel("Number of Issues")
    plt.title("Number of Issues Over Time")
    plt.grid(True)
    plt.tight_layout()

    filename = f"{uuid.uuid4()}_line.png"
    path = os.path.join(GRAPH_DIR, filename)
    plt.savefig(path)
    plt.close()
    return filename
