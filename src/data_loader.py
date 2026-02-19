import pandas as pd
from sklearn.model_selection import train_test_split

def load_and_preprocess_data(filepath):
    
    # data load
    data = pd.read_csv(filepath)
    
    if "Id" in data.columns:
        data = data.drop("Id", axis= 1)
        
    # dependent / independent variables
    X = data.drop("Species", axis= 1)
    y = data["Species"]
    
    # train and test
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size= 0.2, random_state= 101)
    
    return X_train, X_test, y_train, y_test