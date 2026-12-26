## 1. The question

You want to look at data, try something, and see the result at once. A program runs from the top to the bottom every time. Is there a better way?

## 2. The six steps

| Step | What we learn |
| --- | --- |
| 1. Cells | Small pieces of code, and text between them |
| 2. Jupyter | Start it on your computer |
| 3. Order | Why a notebook can lie |
| 4. File | A notebook is JSON |
| 5. Colab | A notebook in your browser, nothing to install |
| 6. GPU | Free, but with limits |

## 3. Start Jupyter

```console
uv add --dev jupyterlab
uv run jupyter lab
```

The browser shows the notebook. The **kernel** is the Python that runs your cells, and it remembers every name until you restart it. The file ends with `.ipynb`.

| Keys | What happens |
| --- | --- |
| Shift + Enter | Run the cell, and go to the next one |
| Esc, then B | A new cell below |
| Esc, then M | The cell becomes text (Markdown) |

## 4. The trap: the hidden order

| Cell | Number | Code |
| --- | --- | --- |
| first | `[1]` | `prices = [3, 4, 5]` |
| second | `[5]` | `total` |
| third | `[4]` | `total = sum(prices)` |

It works for you, because the kernel still knows `total`. For everybody else, it stops with a `NameError`.

**The rule:** before you share a notebook, choose *Restart Kernel and Run All Cells*. In the terminal:

```console
uv run jupyter execute broken.ipynb
```

## 5. Google Colab

- Open [colab.research.google.com](https://colab.research.google.com). You need a Google account.
- Install a package in a cell: `!pip install einops`
- For a GPU: *Runtime > Change runtime type > T4 GPU > Save*
- Check it: `import torch`, then `torch.cuda.is_available()`

The computer is deleted later, with all its files. Save your results to Google Drive, or download them.

## 6. In AI: notebook or program?

| Notebook | Program |
| --- | --- |
| Look at data | A training of many hours |
| Try an idea, draw a chart | Functions with tests |
| Explain something | Work in a team, with Git |

A good way: try it in a notebook, then move it to a file.

## 7. Common mistakes

| Mistake | Better |
| --- | --- |
| Cells ran in a wild order | Restart, and run all |
| A key in a cell | In Colab: Secrets. On your computer: the environment |
| One giant cell | One idea in one cell |
| Files only in Colab | Copy them to Google Drive |

## 8. Your turn

1. Make your first notebook, about your own steps.
2. Repair `broken.ipynb`.
3. Take only the code out of a notebook.

## 9. Check yourself

1. You delete a cell. Does the kernel forget the names that it made?
2. What does the number in `[5]` tell you?
3. Is the free GPU in Colab always there?

## Answers

**Tasks:** see `answers.py`.

**Check yourself:** 1. No. Only a restart does that. 2. It was the fifth cell that ran. 3. No. It depends on how many people use Colab.

## Read more

- [JupyterLab documentation](https://jupyterlab.readthedocs.io/)
- [Colab: frequently asked questions](https://research.google.com/colaboratory/faq.html)
