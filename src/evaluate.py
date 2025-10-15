from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, roc_auc_score

def evaluate_model(model, X_test, y_test):
    """Evaluate a trained model on test data and return performance metrics."""
    y_pred = model.predict(X_test)
    
    # Some models may not have predict_proba (like plain SVMs)
    try:
        y_prob = model.predict_proba(X_test)[:, 1]
    except AttributeError:
        y_prob = None
    
    results = {
        "accuracy": accuracy_score(y_test, y_pred),
        "precision": precision_score(y_test, y_pred, pos_label="good"),
        "recall": recall_score(y_test, y_pred, pos_label="good"),
        "f1": f1_score(y_test, y_pred, pos_label="good")
    }

    if y_prob is not None:
        results["roc_auc"] = roc_auc_score((y_test == "good").astype(int), y_prob)
    
    return results
