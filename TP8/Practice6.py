from abc import ABC, abstractmethod


class MLModel(ABC):

    @abstractmethod
    def train(self, X, y):
        pass

    @abstractmethod
    def predict(self, X):
        pass


class LinearRegression(MLModel):

    def train(self, X, y):
        print("Training Linear Regression")

    def predict(self, X):
        return [x * 2 for x in X]


class DecisionTree(MLModel):

    def train(self, X, y):
        print("Training Decision Tree")

    def predict(self, X):
        return [1 if x >= 3 else 0 for x in X]


class NeuralNetwork(MLModel):

    def train(self, X, y):
        print("Training Neural Network")

    def predict(self, X):
        return [x ** 2 for x in X]


# Polymorphism function
def run_model(model):
    X = [1, 2, 3, 4, 5]
    y = [2, 4, 6, 8, 10]

    model.train(X, y)

    print("Model:", type(model).__name__)
    print("Prediction:", model.predict(X))
    print("------------------------")


# Create objects
models = [
    LinearRegression(),
    DecisionTree(),
    NeuralNetwork()
]

for model in models:
    run_model(model)