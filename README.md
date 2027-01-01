# PyTorch-Basics

Six small Python files that teach PyTorch from zero. They start with plain Python classes and end with a tiny model that learns which letter comes next.
<img width="1344" height="1458" alt="image" src="https://github.com/user-attachments/assets/1d0991ba-1afa-4fc0-b0d0-9cb00884705a" />

## Concept: a model is numbers that learn

A model holds some numbers, called **weights**. At first they are random, so the guesses are wrong. Training repeats the same moves until the guesses are good:

1. **Guess** with the weights you have now.
2. **Measure** how wrong the guess is. This is the loss.
3. **Ask** which way each weight should move. This is the gradient.
4. **Move** each weight a little.

The data never changes. Only the weights change.

## Files

| File | What it teaches |
| --- | --- |
| `1_classes.py` | Class, `__init__`, parent and child, `super()` |
| `2_tensors.py` | What a tensor is, and where its numbers come from |
| `3_training.py` | Guess, loss, gradient, and one training step by hand |
| `4_loop.py` | The training loop by hand, with one example and then four |
| `6_module.py` | The same loop with `nn.Module` and an optimizer |
| `9_embedding.py` | A table of weights, softmax, cross-entropy, and the next-letter model |

## How to run

You need Python 3.12 and PyTorch. In PowerShell:

```powershell
py -m pip install torch
cd "D:\Github\LLM\PyTorch-Basics"
py 9_embedding.py
```

- `py -m pip install torch` installs PyTorch. You only do this once.
- `cd` moves into the project folder.
- `py 9_embedding.py` runs the file. Change the name to run another file.

## The final program

The text is `abcabc...`, so after `a` comes `b`, after `b` comes `c`, and after `c` comes `a`. The letters are numbers: a = 0, b = 1, c = 2.

```python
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

xs = torch.tensor([0, 1, 2])  # input
ys = torch.tensor([1, 2, 0])  # target

for step in range(100):
    guess = model(xs)
    loss = F.cross_entropy(guess, ys)
    opt.zero_grad()
    loss.backward()
    opt.step()
    if step % 20 == 0:
        print("step =", step, "loss =", round(loss.item(), 3))

letters = ["a", "b", "c"]
best = model(xs).argmax(dim=1)
for i in range(3):
    print("after", letters[i], "comes", letters[best[i].item()])
```

### Line by line

**Build**

- `import torch`, `nn` and `F` load PyTorch, the model parts, and functions such as `cross_entropy`.
- `class NextLetter(nn.Module):` makes a model. `nn.Module` is the parent class.
- `def __init__(self, vocab_size):` is the setup. `vocab_size` is how many different letters there are.
- `super().__init__()` runs the parent's setup.
- `self.table = nn.Embedding(vocab_size, vocab_size)` makes a table of random weights. It has one row for each letter, and one score for each possible next letter.
- `def forward(self, idx):` says how to guess. `return self.table(idx)` looks up the row for each letter.
- `model = NextLetter(3)` builds the model for 3 letters.
- `opt = torch.optim.SGD(model.parameters(), lr=0.1)` makes the optimizer, the tool that changes the weights. `lr` is the size of each move.
- `xs` holds the inputs, and `ys` holds the right answers.

**Train**

- `for step in range(100):` repeats 100 times.
- `guess = model(xs)` gets three rows of scores.
- `loss = F.cross_entropy(guess, ys)` measures how wrong the scores are.
- `opt.zero_grad()` clears the old gradient.
- `loss.backward()` finds the new gradient.
- `opt.step()` uses the gradient to change the weights.
- `if step % 20 == 0:` is true every 20 rounds, so the `print` below it shows the loss 5 times.

**Use**

- `letters` turns a number back into a letter.
- `best = model(xs).argmax(dim=1)` finds the position of the biggest score in each row.
- `for i in range(3):` goes through the three letters.
- `letters[best[i].item()]` is the model's answer, shown as a letter.

### Sample output

```text
step = 0 loss = 1.304
step = 20 loss = 0.843
step = 40 loss = 0.572
step = 60 loss = 0.414
step = 80 loss = 0.317
after a comes b
after b comes c
after c comes a
```

The loss numbers are different each time, because the table starts random. The letters should be the same.

## Key words

- **Tensor:** a list or table of numbers that PyTorch can do math on.
- **Weight (parameter):** a number the model is allowed to change when it learns.
- **Loss:** one number that says how wrong the guess is. Lower is better.
- **Gradient:** says which way the loss goes when a weight goes up, and how fast.
- **Learning rate (`lr`):** how big each move is.
- **Optimizer:** the tool that moves the weights.
- **Embedding:** a table of weights. Give it a row number, and it gives back that row.
- **Softmax:** turns scores into chances that add up to 1.
- **Cross-entropy:** the loss for picking one answer from many. It is `-log(chance of the right answer)`.

## Mistakes I learned from

- **The loss went down, but the letter was wrong.** `SGD` with `lr=0.01` was too slow for 100 rounds. `lr=0.1` fixed it.
- **`argmax()` without `dim=1`** looks at all 9 scores together. `argmax(dim=1)` gives one answer for each row.

## Log

| Date | What I did |
| --- | --- |
| 2027-01-01 | Finished all 20 steps of the guide, from classes to the next-letter model. |

Next: build `TinyNet` in the Neural LLM project. It is the same class as `NextLetter`, with more letters.
