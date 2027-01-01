import torch 
import torch.nn as nn


class Doubler (nn.Module):
    def __init__(self):
        super().__init__()
        self.w = nn.Parameter(torch.tensor(1.0))

    def forward(self,x):
        return self.w * x

model = Doubler()

xs = torch.tensor ([1.0, 2.0, 3.0, 4.0])
ys = torch.tensor ([2.0, 4.0, 6.0, 8.0])

opt = torch.optim.SGD(model.parameters(), lr=0.01)

for step in range (50):
    guess = model(xs)
    loss = ((guess-ys)**2).mean()
    opt.zero_grad()
    loss.backward()
    opt.step()

print("w = ",round(model.w.item(),3))
    

