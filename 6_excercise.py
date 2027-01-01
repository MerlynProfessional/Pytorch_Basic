import torch 
import torch.nn as nn

class Doubler (nn.Module):
    def __init__(self):
        super().__init__()
        self.w = nn.Parameter(torch.tensor(1.0))

    def forward(self,x):
        return self.w * x

model = Doubler()
print(model.forward(3.0))
print(list(model.parameters()))