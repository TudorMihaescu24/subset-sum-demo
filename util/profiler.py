import time
import dataclasses
from typing import Union, Optional

import matplotlib.pyplot as plt

SCALE_LINEAR = 1
SCALE_LOG = 2
SCALE_BOTH = 3

class Profiler:
    class Operation:
        def __init__(self):
            self._count = 0

        def count(self, increment=1):
            self._count += increment

        def divide(self, val):
            self._count //= val

    @dataclasses.dataclass
    class _Group:
        operations: dict[str, dict[int, Union["Profiler.Operation", float]]] = dataclasses.field(default_factory=dict)
        scaleType: int = SCALE_LINEAR

    def __init__(self, name: str = "Performance"):
        self._name = name
        self._groups: dict[str, Profiler._Group] = {}
        self._nrColumns: int = 1

    def _addGroupAndSeries(self, groupName: Optional[str], seriesName: str):
        if groupName is None:
            groupName = seriesName
        group = self._groups.setdefault(groupName, Profiler._Group())
        series = group.operations.setdefault(seriesName, {})
        return series

    def createOperation(self, name: str, size: int, group: Optional[str]=None):
        series = self._addGroupAndSeries(group, name)
        if size not in series:
            series[size] = Profiler.Operation()
        return series[size]
    
    def addTime(self, name: str, size: int, elapsed: float, group=None):
        series = self._addGroupAndSeries(group, name)
        if size not in series:
            series[size] = 0.0
        elif not isinstance(series[size], float):
            raise Exception(f"series {name} from group {None} can't be used for time measurement")
        series[size] += elapsed

    def setScale(self, groupName: str, scaleType: int):
        group = self._groups.setdefault(groupName, Profiler._Group())
        group.scaleType = scaleType

    def setNrColumns(self, nrColumns: int):
        if nrColumns < 1 or nrColumns > 4:
            raise Exception("nrColumns should be between 1 and 4")
        self._nrColumns = nrColumns
    
    def report(self):
        if len(self._groups) == 0:
            return
        nrPlots = len(self._groups) + sum(g.scaleType == SCALE_BOTH for g in self._groups.values())
        if self._nrColumns > 1:
            nrRows = (nrPlots + self._nrColumns - 1) // self._nrColumns
            fig, axes = plt.subplots(nrRows, self._nrColumns)
            fig.set_size_inches(4 * self._nrColumns, 3 * nrRows)
            if nrRows > 1:
                axes1 = []
                for i in range(self._nrColumns):
                    axes1 += [row[i] for row in axes]
                axes = axes1
        else:
            fig, axes = plt.subplots(nrPlots)
            fig.set_size_inches(4, 3 * nrPlots)
            if nrPlots == 1:
                axes = [axes]
        fig.tight_layout(pad=2)
        fig.canvas.manager.set_window_title(self._name)
        idx = 0
        for groupName, group in self._groups.items():
            if group.scaleType == SCALE_BOTH:
                indices = [idx, idx + 1]
            else:
                indices = [idx]
            ymax = 1
            for name1, ops1 in group.operations.items():
                ops1 = sorted(ops1.items())
                x = [op1[0] for op1 in ops1]
                if isinstance(ops1[0][1], Profiler.Operation):
                    y = [op1[1]._count for op1 in ops1]
                else:
                    y = [op1[1] for op1 in ops1]
                ymax = max(ymax, max(y))
                for i in indices:
                    axes[i].plot(x, y, label=name1)
            if group.scaleType == SCALE_LINEAR or group.scaleType == SCALE_BOTH:
                axes[idx].set_ylim(ymin=-ymax / 25, ymax = ymax * 1.2)
            for i in indices:
                axes[i].set_title(groupName)
                if len(group.operations) > 1:
                    axes[i].legend()
            if group.scaleType == SCALE_LOG:
                axes[idx].set_yscale("log")
            elif group.scaleType == SCALE_BOTH:
                axes[idx + 1].set_yscale("log")
            idx += len(indices)

        crtTime = time.strftime("%Y-%m-%d-%H-%M")
        plt.savefig(f"{self._name}-{crtTime}.png")
        plt.show()
