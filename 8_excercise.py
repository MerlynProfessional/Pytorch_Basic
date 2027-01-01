import torch
import torch.nn as nn
import torch.nn.functional as F

table = nn.Embedding(3, 5)
# print(table.weight)
# print(table(torch.tensor([0])))

scores = torch.tensor([2.0, 1.0, 0.1]) #Input
print(F.softmax(scores, dim=0))

row = torch.tensor([2.0, 1.0, 0.1]) #Guess
print(F.cross_entropy(row, torch.tensor([0]))) #torch.tensor([0]) is target
print(F.cross_entropy(row, torch.tensor([2])))
print(F.cross_entropy(row, torch.tensor([1])))

