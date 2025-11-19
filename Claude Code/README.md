# Train System Petri Net

A Petri Net model of a circular railroad system with 4 tracks and 2 trains.

## Repository Contents

### `assignment.txt`
Contains the original problem specification:
- System description (4 tracks, 2 trains, circular layout)
- Constraint: no two trains on the same track
- Tasks: model as Petri net, show initial marking, demonstrate 5 firing sequences, analyze deadlock

### `solution.txt`
Complete solution to the assignment including:
- Informal Petri net model (places, transitions, arcs)
- Formal mathematical model (N = (P, T, F, W, M₀))
- Incidence matrix and state equations
- Initial markings with vector notation
- Five firing sequences with mathematical proofs
- Deadlock analysis with formal proof
- P-invariants and T-invariants
- Properties analysis (boundedness, liveness, reachability)

### `train_system_petri_net.py`
Python implementation of the Petri net:
- Executable simulation of the train system
- Demonstrates all 5 firing sequences
- Interactive mode for manual transition firing
- Property verification (boundedness, conservation, liveness)
- No external dependencies (Python 3.7+)

## Running the Code

```bash
python train_system_petri_net.py
```

The program will demonstrate the initial markings, five firing sequences, deadlock analysis, and provide an interactive mode for manual exploration.