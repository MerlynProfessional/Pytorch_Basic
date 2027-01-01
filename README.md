# Basic_Pytorch

<<<<<<< HEAD
Nine small Python files that teach PyTorch from zero. They start with plain Python classes and end with a tiny model that learns which letter comes next.
=======
Six small Python files that teach PyTorch from zero. They start with plain Python classes and end with a tiny model that learns which letter comes next.
<img width="1344" height="1458" alt="image" src="https://github.com/user-attachments/assets/1d0991ba-1afa-4fc0-b0d0-9cb00884705a" />
>>>>>>> 059cf2a878e19b300620fa0852d4848ddee9441f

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
<<<<<<< HEAD
| `1_excercise.py` | Class, `__init__`, parent and child, `super()` |
| `2_excercise.py` | What a tensor is, and where its numbers come from |
| `3_excercise.py` | Guess, loss, gradient, and one training step by hand |
| `4_excercise.py` | The training loop by hand, with one example |
| `5_excercise.py` | The same loop with four examples |
| `6_excercise.py` | A first model with `nn.Module` |
| `7_excercise.py` | Training that model with an optimizer |
| `8_excercise.py` | A table of weights, softmax and cross-entropy |
| `9_excercise.py` | The final program: the next-letter model |
=======
| `1_classes.py` | Class, `__init__`, parent and child, `super()` |
| `2_tensors.py` | What a tensor is, and where its numbers come from |
| `3_training.py` | Guess, loss, gradient, and one training step by hand |
| `4_loop.py` | The training loop by hand, with one example and then four |
| `6_module.py` | The same loop with `nn.Module` and an optimizer |
| `9_embedding.py` | A table of weights, softmax, cross-entropy, and the next-letter model |
>>>>>>> 059cf2a878e19b300620fa0852d4848ddee9441f

## How to run

You need Python 3.12 and PyTorch. In PowerShell:

```powershell
py -m pip install torch
<<<<<<< HEAD
cd "D:\Github\LLM\Basic_Pytorch"
py 9_excercise.py
=======
cd "D:\Github\LLM\PyTorch-Basics"
py 9_embedding.py
>>>>>>> 059cf2a878e19b300620fa0852d4848ddee9441f
```

- `py -m pip install torch` installs PyTorch. You only do this once.
- `cd` moves into the project folder.
<<<<<<< HEAD
- `py 9_excercise.py` runs the file. Change the name to run another file.
=======
- `py 9_embedding.py` runs the file. Change the name to run another file.
>>>>>>> 059cf2a878e19b300620fa0852d4848ddee9441f

## The final program

This is `9_excercise.py`. The model learns an order that repeats: after `anjing` comes `kucing`, after `kucing` comes `bebek`, and after `bebek` comes `anjing`. The model only sees numbers: anjing = 0, kucing = 1, bebek = 2. The class is called `NextLetter`, but the names can be letters or whole words.

### Flow

```mermaid
flowchart TD
    subgraph Build
        A["model = NextLetter(3)<br/>Make a table of random weights"] --> B["xs and ys<br/>Input 0, 1, 2 and target 1, 2, 0"]
    end
    subgraph Train["Train: repeat 100 times"]
        C["guess = model(xs)<br/>Look up one row of scores for each input"] --> D["Loss = F.cross_entropy(guess, ys)<br/>Measure how wrong the guess is"]
        D --> E["opt.zero_grad()<br/>Clear the old gradient"]
        E --> F["Loss.backward()<br/>Find the new gradient"]
        F --> G["opt.step()<br/>Change the weights a little"]
        G -->|next round| C
    end
    subgraph Use
        H["best = model(xs).argmax(dim=1)<br/>Find the biggest score in each row"] --> I["print(...)<br/>after anjing comes kucing"]
    end
    B --> C
    G -->|after 100 rounds| H
```

### Code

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
```

### Line by line

**Build**

- `import torch`, `nn` and `F` load PyTorch, the model parts, and functions such as `cross_entropy`.
- `class NextLetter(nn.Module):` makes a model. `nn.Module` is the parent class.
- `def __init__(self, vocab_size):` is the setup. `vocab_size` is how many different names there are.
- `super().__init__()` runs the parent's setup.
- `self.table = nn.Embedding(vocab_size, vocab_size)` makes a table of random weights. It has one row for each name, and one score for each possible next name.
- `def forward(self, idx):` says how to guess. `return self.table(idx)` looks up the row for each input.
- `model = NextLetter(3)` builds the model for 3 names.
- `opt = torch.optim.SGD(model.parameters(), lr=0.1)` makes the optimizer, the tool that changes the weights. `lr` is the size of each move.
- `xs` holds the inputs, and `ys` holds the right answers.

**Train**

- `for step in range(100):` repeats 100 times.
- `guess = model(xs)` gets three rows of scores.
- `Loss = F.cross_entropy(guess, ys)` measures how wrong the scores are.
- `opt.zero_grad()` clears the old gradient.
- `Loss.backward()` finds the new gradient.
- `opt.step()` uses the gradient to change the weights.
- `if step % 20 ==0 :` is true every 20 rounds, so the `print` below it shows the loss 5 times.

**Use**

- `letters` turns a number back into a name.
- `best = model(xs).argmax(dim=1)` finds the position of the biggest score in each row.
- `for i in range(3):` goes through the three names.
- `letters[best[i].item()]` is the model's answer, shown as a name.

### Sample output

```text
step =  0 loss =  1.49
step =  20 loss =  0.983
step =  40 loss =  0.661
step =  60 loss =  0.468
step =  80 loss =  0.351
after anjing comes kucing
after kucing comes bebek
after bebek comes anjing
```

The loss numbers are different each time, because the table starts random. The last three lines should be the same.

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

- **The loss went down, but the answer was wrong.** `SGD` with `lr=0.01` was too slow for 100 rounds. `lr=0.1` fixed it.
- **`argmax()` without `dim=1`** looks at all 9 scores together. `argmax(dim=1)` gives one answer for each row.

## Log

| Date | What I did |
| --- | --- |
| 2027-01-01 | Finished all 20 steps of the guide, from classes to the next-letter model. |

Next: build `TinyNet` in the Neural LLM project. It is the same class as `NextLetter`, with more letters.
