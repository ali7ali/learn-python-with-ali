"""Lesson 07: continue or stop? Run: uv run early_stop.py"""

best_loss = 0.31
loss = float(input("New loss: "))
epochs_without_progress = int(input("Epochs without progress: "))

if loss < best_loss:
    print("Better: save the model and continue")
elif epochs_without_progress >= 3:
    print("Stop: no progress for a long time")
else:
    print("Not better, but try again")
