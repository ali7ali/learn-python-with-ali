"""Lesson 41: a dataset with len and [ ], and a small loader. PyTorch works in the same way."""


class ReviewData:
    def __init__(self, lines):
        self.lines = lines

    def __len__(self):
        return len(self.lines)

    def __getitem__(self, index):
        text, label = self.lines[index].split(" | ")
        return text, int(label)


def batches(dataset, size):
    """Works with every object that has len and [ ]."""
    for start in range(0, len(dataset), size):
        end = min(start + size, len(dataset))
        yield [dataset[index] for index in range(start, end)]


data = ReviewData(["great film | 1", "so boring | 0", "loved it | 1"])
print(len(data), data[1])
for batch in batches(data, 2):
    print(batch)
