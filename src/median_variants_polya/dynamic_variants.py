from __future__ import annotations

from bisect import bisect_left, insort
from collections import Counter
from collections.abc import Sequence
from heapq import heapify, heappop, heappush

from ._numeric import _mean_of_two_ints


class MedianCollection:
    """Keep integer values sorted for simple median updates.

    Duplicate values are kept separately. The collection may be empty, but
    ``median`` then raises ``ValueError``.
    >>> values = MedianCollection()
    >>> values.add(1)
    >>> values.add(3)
    >>> values.median()
    2.0

    Add and remove take O(n) shifts; median reads take O(1). The list uses
    O(n) space for n stored values.
    """

    def __init__(self) -> None:
        """Create an empty collection.

        >>> len(MedianCollection())
        0

        Time and extra space are O(1).
        """
        self._values: list[int] = []

    def __len__(self) -> int:
        """Return the number of stored values.

        >>> len(MedianCollection())
        0

        Time and extra space are O(1).
        """
        return len(self._values)

    def add(self, value: int) -> None:
        """Insert one integer, keeping duplicates as separate values.

        >>> values = MedianCollection()
        >>> values.add(4)
        >>> values.median()
        4.0

        Time is O(n) shifts, where n is the current length. Storage is O(n).
        """
        insort(self._values, value)

    def remove(self, value: int) -> None:
        """Remove one matching value or raise ``KeyError`` if it is absent.

        >>> values = MedianCollection()
        >>> values.add(4)
        >>> values.remove(4)
        >>> len(values)
        0

        Time is O(n) search and shifts, where n is current length. The collection
        uses O(n) space.
        """
        index = bisect_left(self._values, value)
        if index == len(self._values) or self._values[index] != value:
            raise KeyError(value)
        self._values.pop(index)

    def median(self) -> float:
        """Return the middle value or the mean of both middle values.

        The collection must not be empty.
        >>> values = MedianCollection()
        >>> values.add(1)
        >>> values.add(3)
        >>> values.median()
        2.0

        Time and extra space are O(1); indexing reads the middle values.
        """
        if not self._values:
            raise ValueError("the median of an empty collection is undefined")
        middle = len(self._values) // 2
        if len(self._values) % 2:
            return float(self._values[middle])
        return _mean_of_two_ints(self._values[middle - 1], self._values[middle])


class TwoHeapMedianCollection:
    """Maintain a median as integer values are inserted and removed.

    Duplicate values count separately; remove deletes one occurrence.
    >>> values = TwoHeapMedianCollection()
    >>> values.add(1)
    >>> values.add(3)
    >>> values.median()
    2.0

    Add, remove, and median take O(log(n+1)) amortized heap operations, where
    n is the live value count. The heaps and counters use O(n+1) space,
    including stale entries.
    """

    _REBUILD_SLACK = 64

    def __init__(self) -> None:
        """Create an empty two-heap collection.

        >>> len(TwoHeapMedianCollection())
        0

        Time and extra space are O(1).
        """
        self._lower: list[int] = []
        self._upper: list[int] = []
        self._delayed: Counter[int] = Counter()
        self._counts: Counter[int] = Counter()
        self._lower_size = 0
        self._upper_size = 0

    def __len__(self) -> int:
        """Return the number of live values, excluding delayed removals.

        >>> len(TwoHeapMedianCollection())
        0

        Time and extra space are O(1).
        """
        return self._lower_size + self._upper_size

    def add(self, value: int) -> None:
        """Insert one integer into the lower or upper heap.

        >>> values = TwoHeapMedianCollection()
        >>> values.add(4)
        >>> values.median()
        4.0

        Time is O(log(n+1)) amortized heap work, where n is the live size.
        The collection uses O(n+1) space.
        """
        self._prune_lower()
        if not self._lower or value <= -self._lower[0]:
            heappush(self._lower, -value)
            self._lower_size += 1
        else:
            heappush(self._upper, value)
            self._upper_size += 1
        self._counts[value] += 1
        self._rebalance()

    def remove(self, value: int) -> None:
        """Remove one occurrence or raise ``KeyError`` if it is absent.

        >>> values = TwoHeapMedianCollection()
        >>> values.add(4)
        >>> values.remove(4)
        >>> len(values)
        0

        Time is O(log(n+1)) amortized heap work, where n is the live size.
        The collection uses O(n+1) space.
        """
        if self._counts[value] == 0:
            raise KeyError(value)
        self._prune_lower()
        self._prune_upper()

        self._counts[value] -= 1
        if self._counts[value] == 0:
            del self._counts[value]
        self._delayed[value] += 1

        if self._lower and value <= -self._lower[0]:
            self._lower_size -= 1
            if value == -self._lower[0]:
                self._prune_lower()
        else:
            self._upper_size -= 1
            if self._upper and value == self._upper[0]:
                self._prune_upper()
        self._rebalance()
        self._maybe_rebuild()

    def median(self) -> float:
        """Return the middle value or mean of the two middle values.

        The collection must contain at least one value.
        >>> values = TwoHeapMedianCollection()
        >>> values.add(1)
        >>> values.add(3)
        >>> values.median()
        2.0

        Time is O(log(n+1)) amortized for pruning stale entries, where n is the
        live size. Extra space remains O(n+1) for the collection.
        """
        if not self:
            raise ValueError("the median of an empty collection is undefined")
        self._prune_lower()
        self._prune_upper()
        if self._lower_size > self._upper_size:
            return float(-self._lower[0])
        return _mean_of_two_ints(-self._lower[0], self._upper[0])

    def _prune_lower(self) -> None:
        while self._lower and self._delayed[-self._lower[0]]:
            value = -heappop(self._lower)
            self._consume_delayed(value)

    def _prune_upper(self) -> None:
        while self._upper and self._delayed[self._upper[0]]:
            value = heappop(self._upper)
            self._consume_delayed(value)

    def _consume_delayed(self, value: int) -> None:
        self._delayed[value] -= 1
        if self._delayed[value] == 0:
            del self._delayed[value]

    def _rebalance(self) -> None:
        self._prune_lower()
        self._prune_upper()
        while self._lower_size > self._upper_size + 1:
            value = -heappop(self._lower)
            heappush(self._upper, value)
            self._lower_size -= 1
            self._upper_size += 1
            self._prune_lower()
        while self._lower_size < self._upper_size:
            value = heappop(self._upper)
            heappush(self._lower, -value)
            self._upper_size -= 1
            self._lower_size += 1
            self._prune_upper()
        self._maybe_rebuild()

    def _maybe_rebuild(self) -> None:
        live_size = len(self)
        if len(self._lower) + len(self._upper) <= 2 * live_size + self._REBUILD_SLACK:
            return

        ordered = [value for value, count in self._counts.items() for _ in range(count)]
        ordered.sort()
        middle = (len(ordered) + 1) // 2
        self._lower = [-value for value in ordered[:middle]]
        self._upper = ordered[middle:]
        heapify(self._lower)
        heapify(self._upper)
        self._lower_size = len(self._lower)
        self._upper_size = len(self._upper)
        self._delayed.clear()


def sliding_window_medians(values: Sequence[int], window_size: int) -> list[float]:
    """Return a median for every fixed-size window of integer values.

    ``window_size`` must be from 1 through the input length.
    >>> sliding_window_medians([1, 3, -1], 2)
    [2.0, 1.0]

    Time is O(n log(window_size+1)) amortized heap work, where n is input
    length. Auxiliary space is O(window_size); the output uses
    O(n-window_size+1) space.
    """
    if not 1 <= window_size <= len(values):
        raise ValueError("window_size must be between 1 and the input length")

    window = TwoHeapMedianCollection()
    for value in values[:window_size]:
        window.add(value)

    result = [window.median()]
    for index in range(window_size, len(values)):
        window.remove(values[index - window_size])
        window.add(values[index])
        result.append(window.median())
    return result
