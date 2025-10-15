from sklearn.tree import DecisionTreeClassifier

def get_models():
    """Return a dictionary of initialized classification models."""
    models = {
        "decision_tree": DecisionTreeClassifier(
            random_state=42,
            criterion="entropy",   # or "gini"
            max_depth=5,           # controls complexity
            min_samples_split=10,  # prevents overfitting
        )
    }
    return models
