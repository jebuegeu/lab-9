def batch_generator(iterable, size):
    batch = []

    for item in iterable:
        batch.append(item)

        if len(batch) == size:
            yield batch
            batch = []

    if batch:
        yield batch


numbers = [1, 2, 3, 4, 5, 6, 7, 8]

for batch in batch_generator(numbers, 3):
    print(batch)