
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class WaitingLine:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.total_issued = 0

    def to_text(self):
        result = []
        current = self.head

        while current is not None:
            result.append(current.value)
            current = current.next

        result.append("None")
        return " -> ".join(result)

    def append(self, value):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1
        self.total_issued += 1

        return value

    def remove_first(self):
        if self.head is None:
            raise IndexError("danh sách rỗng, không có phần tử để lấy")

        removed = self.head
        self.head = self.head.next
        removed.next = None
        self.size -= 1

        if self.head is None:
            self.tail = None

        return removed.value

    def remove(self, value):
        if self.head is None:
            return False

        if self.head.value == value:
            self.remove_first()
            return True

        previous = self.head
        current = self.head.next

        while current is not None:
            if current.value == value:
                previous.next = current.next

                if current == self.tail:
                    self.tail = previous

                current.next = None
                self.size -= 1
                return True

            previous = current
            current = current.next

        return False

    def find_position(self, value):
        current = self.head
        position = 1

        while current is not None:
            if current.value == value:
                return position

            current = current.next
            position += 1

        return -1

    def get_number(self):
        next_number = self.total_issued + 1
        ticket = f"VP{next_number:03d}"
        self.append(ticket)
        return ticket


def make_line():
    line = WaitingLine()

    for number in range(1, 5):
        line.append(f"VP{number:03d}")

    return line
