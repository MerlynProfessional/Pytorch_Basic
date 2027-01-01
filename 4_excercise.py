import torch

x=3
answer = 6
w= torch.tensor(1.0, requires_grad = True)


for step in range (50):
    guess = w*x
    loss =(guess - answer)**2
    loss.backward()
    ##loss.backward() = loss/ step you take
    with torch.no_grad():
        w -= 0.01 * w.grad
    w.grad.zero_()
    if step % 10 == 0:
        print("step = " , step , "w = ",round(w.item(), 3), "loss = ", round(loss.item(), 3))

print("final w = ", round (w.item(),3))

print("w from four examples", round(w.item(), 3))
print("guess for 10:", round((w*10).item(),3))


    
