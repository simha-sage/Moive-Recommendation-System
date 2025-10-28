def calculate_rmse(predictions, actuals):
    """Calculate the Root Mean Squared Error (RMSE) between predicted and actual ratings."""
    return np.sqrt(np.mean((predictions - actuals) ** 2))

def evaluate_model(model, testset):
    """Evaluate the model using RMSE on the test set."""
    predictions = model.test(testset)
    actuals = np.array([pred.r_ui for pred in predictions])
    predicted_ratings = np.array([pred.est for pred in predictions])
    
    rmse = calculate_rmse(predicted_ratings, actuals)
    return rmse

def visualize_rmse(rmse_scores):
    """Visualize RMSE scores using a bar chart."""
    plt.figure(figsize=(10, 6))
    plt.bar(range(len(rmse_scores)), rmse_scores, color='skyblue')
    plt.xlabel('Model Variants')
    plt.ylabel('RMSE')
    plt.title('RMSE Comparison of Different Models')
    plt.xticks(range(len(rmse_scores)), [f'Model {i+1}' for i in range(len(rmse_scores))])
    plt.show()