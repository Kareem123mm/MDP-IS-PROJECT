![Robot Navigation · Python · NumPy · Tkinter](.github/cover.png)

# Robot navigation with value iteration

Which path would a robot take if each move had a chance of going sideways? Explore a Markov decision process in a 4×4 grid world. The app places the policy, state values, simulation and statistics side by side in four tabs.

## Try an experiment

From the project folder, use a Python installation with Tkinter support.

```sh
python -m pip install numpy matplotlib
python app_gui.py
```

1. Pick a low noise level and select **Run Value Iteration**. Inspect the policy arrows and the value chart.
2. Pick a starting state and choose **Simulate Robot**. Follow the agent through the hallway.
3. Increase noise, solve again and compare the route from the same starting state.

| Control | Effect |
| :--- | :--- |
| Gamma | How much the agent values future rewards |
| Noise | How often a move can depart from the intended direction |
| Epsilon | The tolerance the solver uses when deciding to stop |

## Source guide

[Environment](mdp.py) → [Value iteration](value_iteration.py) → [Simulation](simulation.py) → [Tkinter interface](app_gui.py)

Read the [project documentation](PROJECT_DOCUMENTATION.md) for the model and implementation details.

---

[More projects by Kareem Elghetany](https://github.com/Kareem123mm)

