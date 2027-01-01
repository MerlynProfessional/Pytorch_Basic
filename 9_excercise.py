import torch
import torch.nn as nn
import torch.nn.functional as F

class NextLetter(nn.Module):
    def __init__(self, vocab_size):
        super().__init__()
        self.table = nn.Embedding(vocab_size, vocab_size)

    def forward(self, idx):
        return self.table(idx)

model = NextLetter(3)
opt = torch.optim.SGD(model.parameters(), lr=0.1)

xs = torch.tensor([0, 1, 2]) #Input
ys = torch.tensor([1, 2, 0]) #Target

for step in range(100):
    guess = model(xs)
    Loss = F.cross_entropy(guess, ys)
    opt.zero_grad()
    Loss.backward()
    opt.step()
    if step % 20 ==0 :
        print( "step = ", step, "loss = ", round(Loss.item(), 3))

letters = ["anjing", "kucing", "bebek"]
best = model(xs).argmax(dim=1)
for i in range(3):
    print("after", letters[i], "comes", letters[best[i].item()])


