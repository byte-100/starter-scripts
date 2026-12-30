import torch
import torch.nn as nn

torch.manual_seed(42)
x = torch.randn(4, 3)  # batch of 4 samples, 3 features
model = nn.Linear(3, 1)
output = model(x)

print("Input shape:", x.shape)
print("Output shape:", output.shape)
print(output.detach())