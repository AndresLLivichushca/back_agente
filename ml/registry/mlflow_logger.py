import mlflow

def log_run(model_name, accuracy):
    mlflow.set_experiment("sneakers_cnn")

    with mlflow.start_run():
        mlflow.log_param("model", model_name)
        mlflow.log_metric("accuracy", accuracy)
        mlflow.log_artifact("cnn_sneakers.pt")
