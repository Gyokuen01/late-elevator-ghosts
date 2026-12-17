#!/usr/bin/env python3
"""Late Elevator: one-line funniest excuse for being late (elevator ghosts).

Deterministic, standard-library only. Prints exactly one line.
"""

EXCUSE = (
    "Sorry I'm late \u2014 the elevator stopped on floor 13, a ghost named "
    "Ratna held my ID card hostage for 22 minutes, and she only let me go "
    "after I promised to tell HR she had been working from home since 1998."
)


def main() -> None:
    print(EXCUSE)


if __name__ == "__main__":
    main()
