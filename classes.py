class Node:
    def __init__(self, value):
        self.value = value
        self.next_node = None
        self.previous_node = None


class SinglyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0  # może być z podłogą, może być bez

    def add_at_beginning(self, value):
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next_node = self.head  # nastepny nowego to stary pierwszy element
            self.head = (
                new_node  # nowy pierwszy element listy to nowo stworzony element
            )
        self.size += 1

    def add_at_end(self, value):
        new_node = Node(value)
        if self.head is None:  # dla pustej listy
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next_node = new_node  # nastepny element ogona to nowy wezel
            self.tail = new_node  # koniec listy to nowy wezel
        self.size += 1

    def remove_from_beginning(self):
        if self.head is None:
            return None  # nie rób nic
        removed_value = self.head.value
        self.head = self.head.next_node
        self.size -= 1

        if self.head is None:
            self.tail = None
        return removed_value

    def remove_from_end(self):
        if self.head is None:
            return None

        # lista jednoelementowa
        if self.head == self.tail:
            removed_value = self.head.value
            self.head = None
            self.tail = None
            self.size -= 1
            return removed_value

        # dwa lub więcej elementów
        current = self.head
        next_node = current.next_node

        while next_node.next_node is not None:
            current = next_node
            next_node = current.next_node

        removed_value = next_node.value
        next_node = None
        current.next_node = None
        self.tail = current
        self.size -= 1
        return removed_value

    def remove_value(self, value):
        if self.head is None:
            return None
        elif self.head.value == value:
            removed_value = self.head.value
            if self.head.next_node is None:
                self.head = None
                self.tail = None
            else:
                self.head = self.head.next_node

            self.size -= 1
            return removed_value
        else:
            current = self.head
            next_node = current.next_node

            while next_node is not None:
                if next_node.value == value:
                    removed_value = next_node.value
                    current.next_node = next_node.next_node
                    self.size -= 1
                    if next_node.next_node is None:
                        self.tail = current
                    return removed_value
                else:
                    current = next_node
                    next_node = current.next_node

    def find(self, value):
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next_node
        return None

    def to_list(self):
        nums = []
        current = self.head

        while current is not None:
            nums.append(current.value)
            current = current.next_node

        return nums

    def count_elements(self):
        return self.size
