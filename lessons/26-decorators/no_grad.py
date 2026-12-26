"""One tool, two ways to use it, like torch.no_grad. Run: uv run no_grad.py"""

from contextlib import contextmanager

state = {"grad": True}


@contextmanager
def no_grad():
    """Switch the gradients off, and later back to the old value."""
    old = state["grad"]
    state["grad"] = False
    try:
        yield
    finally:
        state["grad"] = old


with no_grad():
    print("inside:", state["grad"])
print("after:", state["grad"])


@no_grad()
def evaluate():
    print("evaluate:", state["grad"])


evaluate()
print("after:", state["grad"])
