# The cost of a shortcut

The plate compares two policies computed on the same gridworld. It asks how the best intended route changes when an action can move the agent sideways. It uses value iteration with known transition rules, a dynamic-programming method described by Sutton and Barto. [Reinforcement Learning: An Introduction, §4.4](https://web.stanford.edu/class/psych209/Readings/SuttonBartoIPRLBook2ndEd.pdf#page=113)

## Environment

- The grid has **27 columns and 13 rows**. The circle is the start. The diamond is the goal.
- Each state offers four cardinal actions. An action that encounters a wall or the edge of the grid leaves the agent in place.
- The model with **0% slip** executes the intended action every time. The model with **20% slip** executes it 80% of the time and either perpendicular action 10% of the time each.
- Every move earns **−1**, including a blocked move or a move into the goal. Entering the hatched failure zone earns **−45** in place of the ordinary step reward. Reaching the goal or failure zone ends the episode.
- Both models use a discount factor of **0.98**.

## Computation

For each nonterminal cell, every sweep evaluates the expected sum of immediate reward and discounted successor value for all four actions. The new value of the cell is the largest of those expectations. Terminal cells have zero continuation value.

```text
V_next(s) = max_a Σ_s' P(s' | s, a) [ r(s, a, s') + γ V(s') ]
```

Sweeps start at zero, update all cells from the previous sweep, and stop when the largest change is below `1e-11`. The generator extracts a greedy policy and traces its chosen moves from start to goal, using the intended direction at each cell. The 20% slip probability shapes the policy during planning. Both plotted traces follow the intended directions, so their lengths describe the routes drawn in the figure.

The **dashed shortcut** runs along the failure zone in **24 intended moves**. The **solid detour** makes **36 intended moves** above the wall. The region beside the shortcut is cheap to traverse when each move is reliable. With sideways slip, each action along that region carries a chance of ending the episode with a penalty. The longer route is preferable under those transition rules.

The grid, obstacle and failure region are defined in the same Python file that computes the paths. The two theme assets share the same geometry. [Generator source](../scripts/generate_plate.py) · [Regeneration instructions](SETUP.md)
