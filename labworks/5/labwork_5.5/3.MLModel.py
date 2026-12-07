from abc import ABC, abstractmethod

class MLModel(ABC):

    @abstractmethod
    def train(self):
        pass

    @abstractmethod
    def predict(self):
        pass


class LinearRegressionModel(MLModel):

    def train(self):
        print("Linear Regression Model is training")

    def predict(self):
        print("Linear Regression Model is predicting")


class DecisionTreeModel(MLModel):

    def train(self):
        print("Decision Tree Model is training")

    def predict(self):
        print("Decision Tree Model is predicting")


# Creating objects

model1 = LinearRegressionModel()
model2 = DecisionTreeModel()


# Using same methods

print("Linear Regression:")
model1.train()
model1.predict()

print("\nDecision Tree:")
model2.train()
model2.predict()