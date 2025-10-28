# utils.py

def load_json(file_path):
    """Load a JSON file and return its contents."""
    import json
    with open(file_path, 'r') as f:
        return json.load(f)

def save_json(data, file_path):
    """Save data to a JSON file."""
    import json
    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)

def plot_histogram(data, title, xlabel, ylabel):
    """Plot a histogram of the given data."""
    import matplotlib.pyplot as plt
    plt.figure(figsize=(10, 6))
    plt.hist(data, bins=30, alpha=0.7, color='blue')
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(axis='y', alpha=0.75)
    plt.show()