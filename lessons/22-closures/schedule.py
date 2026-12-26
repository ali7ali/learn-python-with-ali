"""A learning rate schedule as a closure. Run: uv run schedule.py"""


def make_warmup(steps):
    """Return a function that grows from 0 to 1, and then stays at 1."""

    def factor(step):
        if step < steps:
            return (step + 1) / steps
        return 1.0

    return factor


warmup = make_warmup(4)
print([warmup(step) for step in range(6)])
