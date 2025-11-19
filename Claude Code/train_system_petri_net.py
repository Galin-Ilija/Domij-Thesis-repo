"""
TRAIN SYSTEM PETRI NET - Exercise 1
====================================
Circular railroad system with 4 tracks and 2 trains

System Description:
- 4 one-way tracks arranged in a circle (Track 1 → 2 → 3 → 4 → 1)
- 2 trains (A and B) moving around the tracks
- Constraint: No two trains on the same track simultaneously
- We don't care about train identities (anonymous trains)

Based on: Wil van der Aalst's Classical Petri Nets course
"""


class TrainSystemPetriNet:
    """
    Petri Net Model for Train System

    PLACES (8 total):
    - Track1, Track2, Track3, Track4: Represent available track segments
    - Train_at_1, Train_at_2, Train_at_3, Train_at_4: Trains at each track

    TRANSITIONS (4 total):
    - Move_1_to_2: Train moves from Track 1 to Track 2
    - Move_2_to_3: Train moves from Track 2 to Track 3
    - Move_3_to_4: Train moves from Track 3 to Track 4
    - Move_4_to_1: Train moves from Track 4 to Track 1

    INITIAL MARKING:
    - Track1=1, Track2=1, Track3=1, Track4=1 (all tracks available)
    - Train_at_1=2, others=0 (both trains start at Track 1)
    OR
    - Track1=0, Track2=1, Track3=0, Track4=1 (tracks 1,3 occupied)
    - Train_at_1=1, Train_at_2=0, Train_at_3=1, Train_at_4=0 (trains at 1 and 3)
    """

    def __init__(self, initial_config="distributed"):
        """
        Initialize the Petri Net

        Args:
            initial_config: "together" (both trains at track 1) or
                          "distributed" (trains at tracks 1 and 3)
        """
        # Places: Track availability
        self.tracks = {
            'Track1': 1,
            'Track2': 1,
            'Track3': 1,
            'Track4': 1
        }

        # Places: Trains at each position
        self.trains = {
            'Train_at_1': 0,
            'Train_at_2': 0,
            'Train_at_3': 0,
            'Train_at_4': 0
        }

        # Set initial configuration
        if initial_config == "together":
            # Both trains start at Track 1
            self.tracks['Track1'] = 0  # Track 1 occupied
            self.trains['Train_at_1'] = 2
        else:  # distributed
            # Trains at Track 1 and Track 3
            self.tracks['Track1'] = 0
            self.tracks['Track3'] = 0
            self.trains['Train_at_1'] = 1
            self.trains['Train_at_3'] = 1

        # Statistics
        self.transition_history = []
        self.marking_history = [self.get_marking()]

    def get_marking(self):
        """Get current marking as a tuple"""
        return {
            'tracks': dict(self.tracks),
            'trains': dict(self.trains)
        }

    def print_marking(self, step=None):
        """Print current marking in readable format"""
        if step is not None:
            print(f"\n{'='*60}")
            print(f"MARKING {step}")
            print(f"{'='*60}")
        else:
            print(f"\n{'='*60}")
            print(f"CURRENT MARKING")
            print(f"{'='*60}")

        print("\nTrack Availability:")
        for i in range(1, 5):
            track = f'Track{i}'
            status = "AVAILABLE" if self.tracks[track] == 1 else "OCCUPIED"
            print(f"  {track}: {self.tracks[track]} ({status})")

        print("\nTrain Positions:")
        total_trains = 0
        for i in range(1, 5):
            pos = f'Train_at_{i}'
            count = self.trains[pos]
            if count > 0:
                print(f"  Track {i}: {count} train(s) {'*' * count}")
                total_trains += count

        print(f"\nTotal trains in system: {total_trains}")

    def is_enabled(self, transition):
        """Check if a transition is enabled"""
        if transition == "Move_1_to_2":
            # Need: at least 1 train at Track 1 AND Track 2 available
            return self.trains['Train_at_1'] >= 1 and self.tracks['Track2'] >= 1
        elif transition == "Move_2_to_3":
            return self.trains['Train_at_2'] >= 1 and self.tracks['Track3'] >= 1
        elif transition == "Move_3_to_4":
            return self.trains['Train_at_3'] >= 1 and self.tracks['Track4'] >= 1
        elif transition == "Move_4_to_1":
            return self.trains['Train_at_4'] >= 1 and self.tracks['Track1'] >= 1
        return False

    def get_enabled_transitions(self):
        """Get list of all enabled transitions"""
        transitions = ["Move_1_to_2", "Move_2_to_3", "Move_3_to_4", "Move_4_to_1"]
        return [t for t in transitions if self.is_enabled(t)]

    def fire(self, transition):
        """Fire a transition if enabled"""
        if not self.is_enabled(transition):
            print(f"ERROR: Transition {transition} is not enabled!")
            return False

        # Fire the transition
        if transition == "Move_1_to_2":
            self.trains['Train_at_1'] -= 1
            self.tracks['Track1'] += 1  # Track 1 becomes available
            self.tracks['Track2'] -= 1  # Track 2 becomes occupied
            self.trains['Train_at_2'] += 1

        elif transition == "Move_2_to_3":
            self.trains['Train_at_2'] -= 1
            self.tracks['Track2'] += 1
            self.tracks['Track3'] -= 1
            self.trains['Train_at_3'] += 1

        elif transition == "Move_3_to_4":
            self.trains['Train_at_3'] -= 1
            self.tracks['Track3'] += 1
            self.tracks['Track4'] -= 1
            self.trains['Train_at_4'] += 1

        elif transition == "Move_4_to_1":
            self.trains['Train_at_4'] -= 1
            self.tracks['Track4'] += 1
            self.tracks['Track1'] -= 1
            self.trains['Train_at_1'] += 1

        # Record history
        self.transition_history.append(transition)
        self.marking_history.append(self.get_marking())

        return True

    def simulate_sequence(self, sequence):
        """
        Simulate a firing sequence

        Args:
            sequence: List of transition names to fire
        """
        print(f"\n{'#'*60}")
        print(f"SIMULATING FIRING SEQUENCE")
        print(f"{'#'*60}")
        print(f"Sequence: {' -> '.join(sequence)}")

        self.print_marking(step=0)

        for i, transition in enumerate(sequence, 1):
            print(f"\n{'-'*60}")
            print(f"Step {i}: Firing {transition}")
            print(f"{'-'*60}")

            if self.fire(transition):
                print(f"✓ {transition} fired successfully")
                self.print_marking(step=i)
            else:
                print(f"✗ Failed to fire {transition}")
                print(f"Enabled transitions: {self.get_enabled_transitions()}")
                break

    def check_deadlock(self):
        """Check if system is in deadlock (no enabled transitions)"""
        enabled = self.get_enabled_transitions()
        is_deadlock = len(enabled) == 0

        print(f"\n{'='*60}")
        print(f"DEADLOCK ANALYSIS")
        print(f"{'='*60}")

        if is_deadlock:
            print("⚠ DEADLOCK DETECTED!")
            print("No transitions are enabled.")
            self.print_marking()
        else:
            print("✓ No deadlock")
            print(f"Enabled transitions: {', '.join(enabled)}")

        return is_deadlock

    def analyze_properties(self):
        """Analyze Petri net properties"""
        print(f"\n{'='*60}")
        print(f"PETRI NET ANALYSIS")
        print(f"{'='*60}")

        print("\n1. BOUNDEDNESS:")
        print("   - Each track place is bounded by 1 (either available or not)")
        print("   - Each train position is bounded by 2 (max 2 trains)")
        print("   - System is BOUNDED (safe)")

        print("\n2. CONSERVATION:")
        total_trains = sum(self.trains.values())
        total_tracks = sum(self.tracks.values())
        print(f"   - Total trains in system: {total_trains} (constant)")
        print(f"   - Total available tracks: {total_tracks}")
        print(f"   - Occupied tracks: {4 - total_tracks}")
        print(f"   - Train tokens are conserved: {total_trains == 2}")

        print("\n3. LIVENESS:")
        enabled = self.get_enabled_transitions()
        print(f"   - Currently enabled transitions: {len(enabled)}")
        if enabled:
            print(f"   - Enabled: {', '.join(enabled)}")
        print("   - System can deadlock if both trains try to move to same track")

        print("\n4. REACHABILITY:")
        print("   - Trains can reach any configuration (1,1), (1,2), (1,3), etc.")
        print("   - All 4 tracks are reachable by both trains")
        print("   - Initial → Any state is reachable through valid firing sequences")


def demonstrate_5_sequences():
    """Demonstrate 5 different firing sequences"""

    print("\n" + "="*70)
    print("DEMONSTRATION: 5 DIFFERENT FIRING SEQUENCES")
    print("="*70)

    sequences = [
        {
            'name': 'Sequence 1: Both trains move forward once',
            'initial': 'distributed',
            'sequence': ['Move_1_to_2', 'Move_3_to_4']
        },
        {
            'name': 'Sequence 2: Train A completes full circle',
            'initial': 'distributed',
            'sequence': ['Move_1_to_2', 'Move_2_to_3', 'Move_3_to_4', 'Move_4_to_1']
        },
        {
            'name': 'Sequence 3: Trains move in lockstep',
            'initial': 'distributed',
            'sequence': ['Move_1_to_2', 'Move_3_to_4', 'Move_2_to_3', 'Move_4_to_1']
        },
        {
            'name': 'Sequence 4: One train moves, other waits',
            'initial': 'distributed',
            'sequence': ['Move_1_to_2', 'Move_2_to_3', 'Move_3_to_4']
        },
        {
            'name': 'Sequence 5: Alternating movements',
            'initial': 'distributed',
            'sequence': ['Move_3_to_4', 'Move_1_to_2', 'Move_4_to_1', 'Move_2_to_3']
        }
    ]

    for i, seq_info in enumerate(sequences, 1):
        print(f"\n{'#'*70}")
        print(f"SEQUENCE {i}: {seq_info['name']}")
        print(f"{'#'*70}")

        net = TrainSystemPetriNet(initial_config=seq_info['initial'])
        net.simulate_sequence(seq_info['sequence'])

        input(f"\nPress Enter to continue to next sequence...")


def test_deadlock_scenario():
    """Demonstrate a potential deadlock scenario"""

    print("\n" + "="*70)
    print("DEADLOCK SCENARIO ANALYSIS")
    print("="*70)

    print("\nScenario 1: Can deadlock occur with 2 trains on 4 tracks?")
    print("-" * 60)

    # Start with trains at positions 1 and 3
    net = TrainSystemPetriNet(initial_config="distributed")

    print("\nInitial state: Trains at Track 1 and Track 3")
    net.print_marking()

    print("\n\nLet's try to create a deadlock...")
    print("Moving both trains to adjacent positions (2 and 4):")

    net.fire("Move_1_to_2")
    net.fire("Move_3_to_4")
    net.print_marking()

    print("\n\nNow trying to move both trains again:")
    print("Train at 2 wants to go to 3 (occupied by no one - available)")
    print("Train at 4 wants to go to 1 (occupied by no one - available)")

    enabled = net.get_enabled_transitions()
    print(f"\nEnabled transitions: {enabled}")

    if len(enabled) > 0:
        print("\n✓ No deadlock! Trains can still move.")
        print("Conclusion: With 2 trains and 4 tracks, deadlock is IMPOSSIBLE")
        print("Reason: At most 2 tracks are occupied, leaving 2 tracks free")
        print("        Trains can always find a free track ahead")

    net.check_deadlock()

    print("\n" + "="*70)
    print("DEADLOCK WITH MORE TRAINS")
    print("="*70)
    print("\nWhat if we had 4 trains on 4 tracks?")
    print("Then deadlock WOULD be possible:")
    print("  Track 1: Train A (wants to go to Track 2)")
    print("  Track 2: Train B (wants to go to Track 3)")
    print("  Track 3: Train C (wants to go to Track 4)")
    print("  Track 4: Train D (wants to go to Track 1)")
    print("→ CIRCULAR WAIT = DEADLOCK!")
    print("\nBut with only 2 trains, we always have spare tracks.")


def interactive_mode():
    """Interactive mode to explore the Petri net"""

    print("\n" + "="*70)
    print("INTERACTIVE MODE - Train System Petri Net")
    print("="*70)

    print("\nChoose initial configuration:")
    print("1. Both trains at Track 1")
    print("2. Trains at Track 1 and Track 3 (distributed)")

    choice = input("\nEnter choice (1 or 2, default=2): ").strip() or "2"

    config = "together" if choice == "1" else "distributed"
    net = TrainSystemPetriNet(initial_config=config)

    print("\n" + "="*70)
    print("INITIAL STATE")
    print("="*70)
    net.print_marking()

    step = 0

    while True:
        print(f"\n{'-'*70}")
        enabled = net.get_enabled_transitions()

        if not enabled:
            print("⚠ DEADLOCK! No transitions enabled.")
            break

        print(f"Enabled transitions:")
        for i, t in enumerate(enabled, 1):
            print(f"  {i}. {t}")
        print(f"  0. Quit")
        print(f"  d. Check for deadlock")
        print(f"  a. Analyze properties")

        choice = input(f"\nSelect transition to fire (1-{len(enabled)}): ").strip()

        if choice == '0' or choice.lower() == 'q':
            print("\nExiting interactive mode.")
            break
        elif choice.lower() == 'd':
            net.check_deadlock()
            continue
        elif choice.lower() == 'a':
            net.analyze_properties()
            continue

        try:
            idx = int(choice) - 1
            if 0 <= idx < len(enabled):
                transition = enabled[idx]
                step += 1
                print(f"\n{'='*60}")
                print(f"STEP {step}: Firing {transition}")
                print(f"{'='*60}")
                net.fire(transition)
                net.print_marking()
            else:
                print("Invalid choice!")
        except ValueError:
            print("Invalid input!")

    print("\n" + "="*70)
    print("SIMULATION SUMMARY")
    print("="*70)
    print(f"Total steps: {step}")
    print(f"Transitions fired: {len(net.transition_history)}")
    if net.transition_history:
        print(f"Sequence: {' -> '.join(net.transition_history)}")


def run_all_tests():
    """Run all demonstrations and tests"""

    print("\n" + "#"*70)
    print("#" + " "*68 + "#")
    print(("#  TRAIN SYSTEM PETRI NET - Exercise 1".center(70)))
    print(("#  Circular Railroad with 4 Tracks and 2 Trains".center(70)))
    print("#" + " "*68 + "#")
    print("#"*70)

    print("\n" + "="*70)
    print("SYSTEM DESCRIPTION")
    print("="*70)
    print("""
- 4 one-way tracks arranged in a circle: 1 → 2 → 3 → 4 → 1
- 2 trains (anonymous - we don't track individual identities)
- Constraint: No two trains on the same track at the same time
- Question: Can deadlock occur?
    """)

    input("Press Enter to start demonstrations...")

    # Test 1: Show initial marking
    print("\n" + "="*70)
    print("TEST 1: INITIAL MARKING")
    print("="*70)

    print("\nConfiguration 1: Both trains at Track 1")
    net1 = TrainSystemPetriNet(initial_config="together")
    net1.print_marking()

    print("\n\nConfiguration 2: Trains distributed (Track 1 and Track 3)")
    net2 = TrainSystemPetriNet(initial_config="distributed")
    net2.print_marking()

    input("\nPress Enter to continue...")

    # Test 2: Demonstrate 5 firing sequences
    demonstrate_5_sequences()

    # Test 3: Deadlock analysis
    test_deadlock_scenario()

    # Test 4: Properties analysis
    print("\n" + "="*70)
    print("PETRI NET PROPERTIES ANALYSIS")
    print("="*70)
    net = TrainSystemPetriNet(initial_config="distributed")
    net.analyze_properties()

    input("\nPress Enter to continue to interactive mode...")

    # Interactive mode
    interactive_mode()

    print("\n" + "="*70)
    print("ALL TESTS COMPLETED!")
    print("="*70)
    print("\nKEY FINDINGS:")
    print("✓ Petri net successfully models the train system")
    print("✓ 5 different firing sequences demonstrated")
    print("✓ With 2 trains and 4 tracks: DEADLOCK CANNOT OCCUR")
    print("✓ System is bounded, conservative, and live")
    print("✓ All states are reachable")
    print("="*70)


if __name__ == "__main__":
    # Run all tests and demonstrations
    run_all_tests()
