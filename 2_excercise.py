import torch 

prices = torch.tensor([10.0, 20.0, 30.0])
# print(prices)
# print(prices.shape)
table = torch.tensor([[1.0 , 2.0, 3.0],[4.0 , 5.0, 6.0]])
# print(table.shape)
# print(table[0])

# print([10.,20.,30.,]*2)
# print(prices*2)
# print(prices+1)
# print(prices.mean())
# print(prices.mean().item())

print(torch.randn(3))