class MLModel:
    def __init__(self, model_name, learning_rate):
        self.model_name = model_name
        self.learning_rate = learning_rate

    def train(self):
        print("Training", self.model_name)

    def predict(self, data):
        pass


class LinearRegression(MLModel):

    def train(self):
        print("Training", self.model_name + "...")

    def predict(self, data):
        return 125.5


class DecisionTree(MLModel):

    def train(self):
        print("Training", self.model_name + "...")

    def predict(self, data):
        return "Class A"


class NeuralNetwork(MLModel):

    def __init__(self, model_name, learning_rate, epochs):
        super().__init__(model_name, learning_rate)
        self.epochs = epochs

    def train(self):
        print("Epochs:", self.epochs)
        print("Training", self.model_name + "...")

    def predict(self, data):
        return 0.95
linear = LinearRegression("Linear Regression", 0.01)
tree = DecisionTree("Decision Tree", 0.01)
neural = NeuralNetwork("Neural Network", 0.001, 100)


print("========== MACHINE LEARNING MODELS ==========")

print("\nModel:", linear.model_name)
linear.train()
print("Prediction:", linear.predict(10))

print("\nModel:", tree.model_name)
tree.train()
print("Prediction:", tree.predict(20))

print("\nModel:", neural.model_name)
neural.train()
print("Prediction:", neural.predict(30))
