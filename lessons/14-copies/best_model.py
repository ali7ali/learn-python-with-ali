"""Lesson 14: the puzzle. We save the best weights, and then we lose them."""

losses = [0.9, 0.3, 0.7]
weights = [0.0]
best_loss = 100
best = weights

for loss in losses:
    weights[0] += 1  # a training step changes the weights
    if loss < best_loss:
        best_loss = loss
        best = weights

print("Best loss:", best_loss)
print("Best weights:", best)
