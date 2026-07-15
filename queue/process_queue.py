from collections import deque


def process_queue(commands):
    """Process add/remove commands using FIFO queue behaviour."""
    queue = deque()

    for command, value in commands:
        if command == "add":
            queue.append(value)
        elif command == "remove" and queue:
            queue.popleft()

    return list(queue)


if __name__ == "__main__":
    commands = [
        ("add", "Raushan"),
        ("add", "Alex"),
        ("remove", None),
        ("add", "John"),
        ("remove", None),
    ]

    print(process_queue(commands))  # ['John']