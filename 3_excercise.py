import torch 

x=3.0
answer = 6.0
w = torch.tensor(1.0, requires_grad=True)
# print("w = ", w.item())
guess = w*x
loss =(guess - answer) **2
# print( "guess = ", guess.item())
# print("loss = ", loss.item())

loss.backward()
# print("gradient = ", w.grad.item())

with torch.no_grad():
    w -= 0.01 *w.grad
# print( "new w = ", round(w.item(), 2))
# new_guess = w*x
# print(round(new_guess.item(), 2))
# new_loss =(new_guess -answer) **2
# print("new_loss = ",round(new_loss.item(), 2))


