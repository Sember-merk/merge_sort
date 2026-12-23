import functools
import time
import tracemalloc


def measure_time(func):
    """Замеряет время выполнения функции в миллисекундах."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed_ms = (time.perf_counter() - start) * 1000
        print(f"[{func.__name__}] Время: {elapsed_ms:.4f} мс")
        return result
    return wrapper


def measure_memory(func):
    """Замеряет пиковое потребление памяти при вызове функции (в КБ)."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        tracemalloc.start()
        try:
            result = func(*args, **kwargs)
            _, peak = tracemalloc.get_traced_memory()
        finally:
            tracemalloc.stop()
        print(f"[{func.__name__}] Пик памяти: {peak / 1024:.2f} КБ")
        return result
    return wrapper


def _dfs_recursive_impl(graph: dict[str, list[str]], node: str, visited: set[str]) -> list[str]:
    visited.add(node)
    order = [node]
    for neighbor in graph.get(node, []):
        if neighbor not in visited:
            order.extend(_dfs_recursive_impl(graph, neighbor, visited))
    return order


@measure_time
@measure_memory
def dfs_recursive(graph: dict[str, list[str]], start: str) -> list[str]:
    """Поиск в глубину (рекурсивный вариант) с замером времени и памяти."""
    visited: set[str] = set()
    return _dfs_recursive_impl(graph, start, visited)


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": ["F"],
        "F": [],
    }

    print("Результат рекурсивного DFS:", dfs_recursive(graph, "A"))