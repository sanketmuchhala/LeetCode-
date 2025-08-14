from collections import deque, defaultdict
import bisect

class Router:
    def __init__(self, memoryLimit):
        self.memoryLimit = memoryLimit
        self.queue = deque()  # Store packets in FIFO order
        self.seen = set()     # Set of (source, destination, timestamp) for duplicates
        self.dest_to_timestamps = defaultdict(list)  # destination -> list of timestamps

    def addPacket(self, source, destination, timestamp):
        key = (source, destination, timestamp)
        if key in self.seen:
            return False

        # Remove oldest if memory limit exceeded
        if len(self.queue) >= self.memoryLimit:
            old_src, old_dst, old_time = self.queue.popleft()
            self.seen.remove((old_src, old_dst, old_time))
            self._remove_timestamp(old_dst, old_time)

        # Add the packet
        self.queue.append((source, destination, timestamp))
        self.seen.add(key)
        self.dest_to_timestamps[destination].append(timestamp)
        return True

    def forwardPacket(self):
        if not self.queue:
            return []

        source, destination, timestamp = self.queue.popleft()
        self.seen.remove((source, destination, timestamp))
        self._remove_timestamp(destination, timestamp)
        return [source, destination, timestamp]

    def getCount(self, destination, startTime, endTime):
        timestamps = self.dest_to_timestamps[destination]
        left = bisect.bisect_left(timestamps, startTime)
        right = bisect.bisect_right(timestamps, endTime)
        return right - left

    def _remove_timestamp(self, destination, timestamp):
        # Remove the first occurrence (they're in sorted order)
        idx = bisect.bisect_left(self.dest_to_timestamps[destination], timestamp)
        if 0 <= idx < len(self.dest_to_timestamps[destination]) and self.dest_to_timestamps[destination][idx] == timestamp:
            self.dest_to_timestamps[destination].pop(idx)
