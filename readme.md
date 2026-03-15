Medians and Order Statistics & Elementary Data Structures
Project Overview

• Implementation of algorithms for finding the k-th smallest element in an array
• Implementation of fundamental data structures using Python
• Performance comparison between deterministic and randomized selection algorithms
• Analysis of algorithm efficiency and practical data structure usage

Repository Structure

• part1_selection/
• deterministic_select.py – Median of Medians selection algorithm
• randomized_select.py – Randomized Quickselect algorithm
• benchmark_selection.py – Benchmark script for comparing algorithm performance

• part2_data_structures/
• array_matrix.py – Implementation of array and matrix operations
• stack_queue.py – Stack and queue implementations using arrays
• linked_list.py – Singly linked list implementation

• README.md – Project documentation and instructions

Part 1: Selection Algorithms

• Deterministic selection implemented using the Median of Medians algorithm
• Guarantees worst-case time complexity of O(n)
• Uses grouping and median calculation to determine a reliable pivot

• Randomized selection implemented using Randomized Quickselect
• Achieves expected time complexity of O(n)
• Uses randomly selected pivots for partitioning

• Benchmarking performed using different input distributions
• Random arrays
• Sorted arrays
• Reverse sorted arrays

• Running time measured for multiple input sizes

Part 2: Data Structures
Arrays and Matrices

• Implemented array operations
• insertion
• deletion
• element access
• update

• Matrix implemented using a 2D list structure

Stack

• Implemented using arrays
• Supported operations
• push
• pop
• peek

• Follows Last In First Out (LIFO) principle

Queue

• Implemented using arrays
• Supported operations
• enqueue
• dequeue
• front element access

• Follows First In First Out (FIFO) principle

Linked List

• Implemented singly linked list
• Supported operations
• insertion at beginning
• insertion at end
• deletion
• traversal
• search

Key Findings

• Deterministic selection guarantees worst-case O(n) performance
• Randomized Quickselect performs faster in practice due to lower overhead
• Both algorithms scale linearly with increasing input size
• Arrays allow fast element access but slower insertions and deletions
• Linked lists allow flexible insertions and deletions but slower element access
• Stacks and queues are widely used for data ordering and task management

How to Run the Programs
Run Deterministic Selection
python part1_selection/deterministic_select.py
Run Randomized Selection
python part1_selection/randomized_select.py
Run Benchmark Comparison
python part1_selection/benchmark_selection.py
Run Array and Matrix Implementation
python part2_data_structures/array_matrix.py
Run Stack and Queue Implementation
python part2_data_structures/stack_queue.py
Run Linked List Implementation
python part2_data_structures/linked_list.py
Technologies Used

• Python 3
• Standard Python libraries (random, time, statistics)
• Command line execution

Author