"""Shared visualisation helpers for the power_flow_ac curriculum.

Functions here are stable enough to be imported from any exercise. The goal
is to keep exercise files focused on the physics, not the plotting boilerplate.

As the course progresses we'll add plotters for AC waveforms (§2), phasor
diagrams (§3), and multi-bus networks with complex voltages (§7+).
"""

from __future__ import annotations

from typing import Iterable, Sequence

import matplotlib.pyplot as plt
import networkx as nx
import numpy as np

Branch = tuple[int, int, float]  # (from_node, to_node, value)  -- "value" is R in §1, |Z| or Z later


def _branches_to_graph(branches: Iterable[Branch]) -> nx.Graph:
    g = nx.Graph()
    for i, j, val in branches:
        g.add_edge(i, j, value=val)
    return g


def plot_network(
    branches: Sequence[Branch],
    voltages: np.ndarray | None = None,
    i_inj: np.ndarray | None = None,
    edge_label: str = "R",
    title: str | None = None,
    ax: plt.Axes | None = None,
) -> plt.Axes:
    """Draw a small network as a node-link diagram.

    Parameters
    ----------
    branches : list of (i, j, value) tuples
        Each branch connects node i to node j. "value" is the resistance in §1;
        in later sections it can be |Z|. Used as an edge label.
    voltages : array of node voltages, optional
        If provided, nodes are coloured by voltage and labelled "n: V volts".
    i_inj : array of current injections, optional
        If provided, nodes with non-zero injection get an extra annotation.
    edge_label : str
        What to call the branch value in the edge label legend ("R", "|Z|", etc.).
    title : str, optional
    ax : matplotlib Axes, optional
    """
    g = _branches_to_graph(branches)
    if ax is None:
        _, ax = plt.subplots(figsize=(6, 5))

    pos = nx.spring_layout(g, seed=42)

    if voltages is not None:
        node_colors = [voltages[n] for n in g.nodes()]
        nodes = nx.draw_networkx_nodes(
            g, pos, ax=ax, node_color=node_colors, cmap="viridis",
            node_size=900, edgecolors="black",
        )
        plt.colorbar(nodes, ax=ax, label="Voltage (V)")
    else:
        nx.draw_networkx_nodes(
            g, pos, ax=ax, node_color="lightsteelblue",
            node_size=900, edgecolors="black",
        )

    nx.draw_networkx_edges(g, pos, ax=ax, width=1.5)

    if voltages is not None:
        node_labels = {n: f"{n}\n{voltages[n]:.3g} V" for n in g.nodes()}
    else:
        node_labels = {n: str(n) for n in g.nodes()}
    nx.draw_networkx_labels(g, pos, labels=node_labels, ax=ax, font_size=9)

    edge_labels = {(i, j): f"{edge_label}={v:.3g}" for i, j, v in branches}
    nx.draw_networkx_edge_labels(g, pos, edge_labels=edge_labels, ax=ax, font_size=8)

    if i_inj is not None:
        injected = [(n, i_inj[n]) for n in g.nodes() if abs(i_inj[n]) > 1e-12]
        if injected:
            text = "Injections: " + ", ".join(f"i{n}={v:+.3g} A" for n, v in injected)
            ax.text(0.02, 0.02, text, transform=ax.transAxes, fontsize=8,
                    verticalalignment="bottom", bbox=dict(boxstyle="round", alpha=0.3))

    if title:
        ax.set_title(title)
    ax.set_axis_off()
    return ax


def plot_voltage_profile(
    voltages: np.ndarray,
    node_labels: Sequence[str] | None = None,
    title: str | None = None,
    ax: plt.Axes | None = None,
) -> plt.Axes:
    """Bar chart of node voltages — useful for seeing voltage drop along a feeder."""
    if ax is None:
        _, ax = plt.subplots(figsize=(7, 3.5))
    xs = np.arange(len(voltages))
    labels = node_labels if node_labels is not None else [str(i) for i in xs]
    bars = ax.bar(xs, voltages, color="steelblue", edgecolor="black")
    ax.set_xticks(xs)
    ax.set_xticklabels(labels)
    ax.set_ylabel("Voltage (V)")
    ax.axhline(0, color="black", linewidth=0.5)
    for bar, v in zip(bars, voltages):
        ax.text(bar.get_x() + bar.get_width() / 2, v, f"{v:.3g}",
                ha="center", va="bottom" if v >= 0 else "top", fontsize=8)
    if title:
        ax.set_title(title)
    return ax


def show(*args, **kwargs):
    """Thin wrapper around plt.show so exercises don't need to import matplotlib."""
    plt.show(*args, **kwargs)
