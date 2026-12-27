"""Gives Android's list the rows it asks for, and reuses rows that scrolled away."""

from __future__ import annotations

from typing import TYPE_CHECKING

from android.database import DataSetObserver
from android.view import View, ViewGroup
from android.widget import ListAdapter
from java import dynamic_proxy

from gloria.gui.widgets.row_list.row import Row

if TYPE_CHECKING:
    from gloria.gui.widgets.row_list.row_list import RowList


class RowsAdapter(dynamic_proxy(ListAdapter)):
    def __init__(self, row_list: RowList) -> None:
        super().__init__()
        self.row_list = row_list
        self.rows: dict[int, Row] = {}
        self.observers: list[DataSetObserver] = []

    def items_changed(self) -> None:
        for observer in self.observers:
            observer.onChanged()

    def getView(self, position: int, reused: View | None, parent: ViewGroup) -> View:
        if reused is None:
            row = Row(self.row_list, parent.getContext())
            self.rows[row.native.getId()] = row
        else:
            row = self.rows[reused.getId()]
        row.show(position)
        return row.native

    def getCount(self) -> int:
        return len(self.row_list.items)

    def isEmpty(self) -> bool:
        return not self.row_list.items

    def getItem(self, position: int) -> None:
        return None

    def getItemId(self, position: int) -> int:
        return position

    def hasStableIds(self) -> bool:
        return False

    def getItemViewType(self, position: int) -> int:
        return 0

    def getViewTypeCount(self) -> int:
        return 1

    def areAllItemsEnabled(self) -> bool:
        return True

    def isEnabled(self, position: int) -> bool:
        return True

    def registerDataSetObserver(self, observer: DataSetObserver) -> None:
        self.observers.append(observer)

    def unregisterDataSetObserver(self, observer: DataSetObserver) -> None:
        self.observers.remove(observer)
