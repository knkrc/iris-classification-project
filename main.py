from src.data_loader import load_and_preprocess_data
from src.model import train_model
from sklearn.metrics import classification_report, accuracy_score

def main():
    print("The project is being launched...")
    
    # first step
    print("Data loading...")
    X_train, X_test, y_train, y_test = load_and_preprocess_data("data/Iris.csv")
    
    # second step
    print("The model is being trained...")
    model = train_model(X_train, y_train)
    
    # third step
    print("Being tested...")
    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)
    
    print(f"\nAccuracy: %{accuracy * 100: .2f}")
    print("\n Detailed Report:\n")
    print(classification_report(y_test, predictions))
    
if __name__ == "__main__":
    main()