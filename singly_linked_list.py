from __future__ import annotations
from typing import Optional, Iterable


class Node:
    """A node in a singly linked list."""
    def __init__(self, value: int):
        self.value: int = value
        self.next: Optional[Node] = None


class LinkedList:
    """
    Singly Linked List data structure.

    A singly linked list is a linear data structure consisting of nodes.
    Each node contains:
        - a value (the data stored in the node)
        - a reference (pointer) to the next node in the sequence

    Unlike arrays or Python lists, linked lists do not store elements
    in contiguous memory locations. Instead, each node is dynamically
    allocated and connected by pointers.

    Advantages:
        1. Dynamic Size:
           - The list can easily grow or shrink at runtime
             without the need to reallocate or copy memory.
        2. Efficient Insertions and Deletions:
           - Adding or removing elements at the beginning or middle
             of the list is O(1) once the position is known,
             unlike arrays which may require shifting elements.
        3. Memory Utilization:
           - Nodes are allocated as needed, which can be more efficient
             when the number of elements changes frequently.

    Disadvantages (compared to arrays):
        - Slower random access: to reach the i-th element, we must
          traverse the list sequentially (O(n)).
        - Extra memory usage: each node requires additional storage
          for the pointer to the next node.
        - Poor cache locality: since nodes are not stored contiguously,
          traversal can be slower in practice.

    Use Cases:
        - Implementing stacks, queues, hash tables, and adjacency lists
          for graphs.
        - Situations where frequent insertions/deletions are required
          but random access is not critical.
    """
    def __init__(self):
        self.head: Optional[Node] = None

    def add_to_beginning(self, value: int) -> None:
        """Insert a node at the beginning of the list."""
        new_node = Node(value)
        new_node.next = self.head
        self.head = new_node

    def add_to_end(self, value: int) -> None:
        """Insert a node at the end of the list."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            return

        current_node = self.head
        while current_node.next is not None:
            current_node = current_node.next
        current_node.next = new_node

    def extend(self, values: Iterable[int]) -> None:
        """Append multiple values to the end of the list."""
        for value in values:
            self.add_to_end(value)

    def to_list(self) -> list[int]:
        """Return a Python list of node values."""
        values: list[int] = []
        current_node = self.head
        while current_node is not None:
            values.append(current_node.value)
            current_node = current_node.next
        return values

    def reverse(self) -> None:
        """Reverse the linked list in-place by re-linking pointers."""
        previous_node: Optional[Node] = None
        current_node: Optional[Node] = self.head

        while current_node is not None:
            next_node = current_node.next
            current_node.next = previous_node
            previous_node = current_node
            current_node = next_node

        self.head = previous_node

    def _get_middle_node(self, head_node: Optional[Node]) -> Optional[Node]:
        """Return the middle node of a list using the slow/fast pointer technique."""
        if head_node is None:
            return None

        slow_pointer: Node = head_node
        fast_pointer: Node = head_node

        while fast_pointer.next is not None and fast_pointer.next.next is not None:
            slow_pointer = slow_pointer.next
            fast_pointer = fast_pointer.next.next

        return slow_pointer

    def _merge_sorted_sublists(self, left_head: Optional[Node], right_head: Optional[Node]) -> Optional[Node]:
        """Merge two sorted sublists and return the new head."""
        if left_head is None:
            return right_head
        if right_head is None:
            return left_head

        if left_head.value <= right_head.value:
            result_head = left_head
            result_head.next = self._merge_sorted_sublists(left_head.next, right_head)
        else:
            result_head = right_head
            result_head.next = self._merge_sorted_sublists(left_head, right_head.next)
        return result_head

    def merge_sort(self, head_node: Optional[Node] = None) -> Optional[Node]:
        """
        Sort the linked list using merge sort.
        If head_node is None, sort the entire list starting from self.head and update self.head.
        Returns the head of the sorted list (useful for recursive calls).
        """
        if head_node is None:
            head_node = self.head

        if head_node is None or head_node.next is None:
            return head_node

        middle_node = self._get_middle_node(head_node)
        assert middle_node is not None

        right_half_head = middle_node.next
        middle_node.next = None

        left_sorted_head = self.merge_sort(head_node)
        right_sorted_head = self.merge_sort(right_half_head)

        sorted_head = self._merge_sorted_sublists(left_sorted_head, right_sorted_head)

        if head_node is self.head:
            self.head = sorted_head

        return sorted_head

    @staticmethod
    def merge_two_sorted_lists(first_head: Optional[Node], second_head: Optional[Node]) -> Optional[Node]:
        """Merge two sorted singly linked lists and return the head of the merged sorted list."""
        dummy_head = Node(0)
        tail = dummy_head

        first_current = first_head
        second_current = second_head

        while first_current is not None and second_current is not None:
            if first_current.value <= second_current.value:
                tail.next = first_current
                first_current = first_current.next
            else:
                tail.next = second_current
                second_current = second_current.next
            tail = tail.next

        tail.next = first_current if first_current is not None else second_current
        return dummy_head.next

    def __str__(self) -> str:
        return " -> ".join(str(v) for v in self.to_list())


if __name__ == "__main__":
    linked_list = LinkedList()
    linked_list.extend([3, 1, 5, 2, 4])
    print("Original list:")
    print(linked_list)

    linked_list.reverse()
    print("\nAfter reversing:")
    print(linked_list)

    linked_list.merge_sort()
    print("\nAfter sorting:")
    print(linked_list)

    first_sorted_list = LinkedList()
    second_sorted_list = LinkedList()
    first_sorted_list.extend([1, 3, 5])
    second_sorted_list.extend([2, 4, 6])
    merged_head = LinkedList.merge_two_sorted_lists(first_sorted_list.head, second_sorted_list.head)
    print("\nMerged sorted list:")
    current_node = merged_head
    while current_node is not None:
        end_sep = " -> " if current_node.next is not None else "\n"
        print(current_node.value, end=end_sep)
        current_node = current_node.next
