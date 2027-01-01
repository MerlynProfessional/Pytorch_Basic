import torch


xs = torch.tensor ([1.0, 2.0, 3.0, 4.0])
ys = torch.tensor ([2.0, 4.0, 6.0, 8.0])

w= torch.tensor(1.0, requires_grad = True)

for step in range (50):
    guess = w*xs
    loss =((guess - ys)**2).mean()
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


    
