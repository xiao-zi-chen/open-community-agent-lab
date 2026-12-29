"""Cross-platform available-memory checks with no third-party dependency."""

from __future__ import annotations

import ctypes
import os
import sys
from dataclasses import dataclass


@dataclass(frozen=True)
class MemoryCheck:
    available_gb: float
    floor_gb: float

    @property
    def allowed(self) -> bool:
        return self.available_gb >= self.floor_gb


def _windows_available_bytes() -> int:
    class MemoryStatus(ctypes.Structure):
        _fields_ = [
            ("length", ctypes.c_uint32),
            ("memory_load", ctypes.c_uint32),
            ("total_phys", ctypes.c_uint64),
            ("avail_phys", ctypes.c_uint64),
            ("total_page", ctypes.c_uint64),
            ("avail_page", ctypes.c_uint64),
            ("total_virtual", ctypes.c_uint64),
            ("avail_virtual", ctypes.c_uint64),
            ("avail_extended", ctypes.c_uint64),
        ]

    status = MemoryStatus()
    status.length = ctypes.sizeof(MemoryStatus)
    if not ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
        raise OSError("GlobalMemoryStatusEx failed")
    return int(status.avail_phys)


def available_memory_bytes() -> int:
    if sys.platform == "win32":
        return _windows_available_bytes()
    try:
        with open("/proc/meminfo", encoding="ascii") as handle:
            for line in handle:
                if line.startswith("MemAvailable:"):
                    return int(line.split()[1]) * 1024
    except (FileNotFoundError, OSError, ValueError):
        pass
    return int(os.sysconf("SC_AVPHYS_PAGES") * os.sysconf("SC_PAGE_SIZE"))


def check_memory(floor_gb: float = 1.0) -> MemoryCheck:
    if floor_gb <= 0:
        raise ValueError("floor_gb must be greater than zero")
    available_gb = available_memory_bytes() / (1024**3)
    return MemoryCheck(available_gb=available_gb, floor_gb=floor_gb)

