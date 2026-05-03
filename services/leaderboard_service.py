from typing import TYPE_CHECKING, override

import matplotlib.pyplot as plt

from core import ILeaderboardService

if TYPE_CHECKING:
    from matplotlib.figure import Figure


class LeaderboardService(ILeaderboardService):
    @override
    def build_graph(self, user_data: dict[str, int]) -> Figure:

        data = user_data.items()
        sorted_data = sorted(data, key=lambda x: x[1], reverse=True)

        top_20 = sorted_data[:20]
        others = sorted_data[20:]

        labels = [item[0] for item in top_20]
        values = [item[1] for item in top_20]

        if others:
            others_sum = sum(item[1] for item in others)
            labels.append("Other")
            values.append(others_sum)

        fig, ax = plt.subplots(figsize=(12, 8))  # pyright: ignore[reportUnknownMemberType]

        _ = ax.pie(
            values,
            labels=labels,
            autopct="%1.1f%%",
            startangle=140,
        )

        _ = ax.set_title("Top 20 Users")  # pyright: ignore[reportUnknownMemberType]

        return fig
