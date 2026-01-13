def detect_pattern(problem: str) -> str:
    text = problem.lower()

    if "window" in text or "substring" in text:
        return "Sliding Window"
    if "tree" in text or "graph" in text:
        return "DFS / BFS"
    if "minimum" in text or "maximum" in text:
        return "Greedy"
    if "dp" in text or "dynamic" in text:
        return "Dynamic Programming"
    if "sorted" in text and "search" in text:
        return "Binary Search"

    return "General Problem Solving"
