import torch
import torch.nn as nn
import torch.nn.functional as F

class BinaryClassifier(nn.Module):
    """
    A simple feedforward neural network for binary classification.
    """
    def __init__(self, input_size, hidden_size1=64, hidden_size2=32, dropout_rate=0.2):
        """
        Initializes the model layers.

        Args:
            input_size (int): The number of input features.
            hidden_size1 (int): Number of neurons in the first hidden layer. Default is 64.
            hidden_size2 (int): Number of neurons in the second hidden layer. Default is 32.
            dropout_rate (float): Dropout rate for regularization. Default is 0.2.
        """
        super(BinaryClassifier, self).__init__()
        # First hidden layer
        self.fc1 = nn.Linear(input_size, hidden_size1)
        # Second hidden layer
        self.fc2 = nn.Linear(hidden_size1, hidden_size2)
        # Output layer for binary classification (single output)
        self.fc3 = nn.Linear(hidden_size2, 1)
        # Dropout layer for regularization
        self.dropout = nn.Dropout(dropout_rate)
        # Sigmoid activation for binary output (probability)
        self.sigmoid = nn.Sigmoid()

    def forward(self, x):
        """
        Defines the forward pass of the model.

        Args:
            x (torch.Tensor): Input tensor of shape (batch_size, input_size).

        Returns:
            torch.Tensor: Output tensor of shape (batch_size, 1) with values between 0 and 1.
        """
        # Apply ReLU activation to the first hidden layer
        x = F.relu(self.fc1(x))
        # Apply ReLU activation to the second hidden layer
        x = F.relu(self.fc2(x))
        # Apply dropout
        x = self.dropout(x)
        # Pass through the output layer
        x = self.fc3(x)
        # Apply sigmoid to get a probability output
        x = self.sigmoid(x)
        return x

# Example usage:
if __name__ == "__main__":
    # Define input size (e.g., number of features in your dataset)
    INPUT_SIZE = 10

    # Instantiate the model
    model = BinaryClassifier(input_size=INPUT_SIZE)

    # Print the model architecture
    print(model)

    # Example forward pass with a dummy batch of 5 samples
    dummy_input = torch.randn(5, INPUT_SIZE)
    output = model(dummy_input)
    print(f"Output shape: {output.shape}")
    print(f"Output probabilities: {output.squeeze()}")