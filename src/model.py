from sklearn.neighbors import KNeighborsClassifier

def train_model(X_train, y_train, n_neighbors= 3):
    
    # it trains and returns a KNN Model.
    knn = KNeighborsClassifier(n_neighbors= n_neighbors)
    knn.fit(X_train, y_train)
    
    return knn