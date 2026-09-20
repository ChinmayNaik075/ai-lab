# Week 1 (b): Vacuum Cleaner Agent - two rooms, A and B
#
# 1. Simple reflex agent: chooses an action only from the current percept
#    (location, status) using condition-action rules. It has no memory, so it
#    never knows when the whole area is clean and keeps moving.
# 2. Goal-based agent: keeps an internal model of both rooms and acts only
#    until the goal state "A and B are both Clean" is reached, then stops.

USN = "1WN24CS075"


def simple_reflex_agent(location, status):
    if status == "Dirty":
        return "Suck"
    return "Right" if location == "A" else "Left"


def execute(world, location, action):
    """Apply an action to the world and return the new location."""
    if action == "Suck":
        world[location] = "Clean"
    elif action == "Right":
        location = "B"
    elif action == "Left":
        location = "A"
    return location


def run_simple_reflex(world, location, steps=4):
    print("\n--- Simple Reflex Agent ---")
    world = dict(world)
    for step in range(1, steps + 1):
        percept = (location, world[location])
        action = simple_reflex_agent(*percept)
        location = execute(world, location, action)
        print(f"Step {step}: percept={percept} -> action={action:5}  rooms={world}")
    print("(A simple reflex agent has no goal test, so it would keep moving forever.)")


def run_goal_based(world, location):
    print("\n--- Goal Based Agent ---")
    world = dict(world)
    model = {"A": None, "B": None}     # what the agent believes about each room
    goal = {"A": "Clean", "B": "Clean"}
    step = 0
    while model != goal:
        step += 1
        model[location] = world[location]          # sense current room
        if model[location] == "Dirty":
            action = "Suck"
        elif model == goal:
            print(f"Step {step}: both rooms known clean -> goal reached")
            break
        else:
            action = "Right" if location == "A" else "Left"
        location = execute(world, location, action)
        if action == "Suck":
            model[location] = "Clean"
        print(f"Step {step}: action={action:5}  location={location}  model={model}")
    print(f"Goal state {goal} reached. Performance: {step} steps.")


def ask(prompt, options):
    while True:
        value = input(prompt).strip().capitalize()
        if value in options:
            return value
        print(f"Please enter one of {options}")


def main():
    print(f"USN: {USN}")
    location = ask("Enter initial location of vacuum (A/B): ", ["A", "B"])
    world = {
        "A": ask("Enter status of room A (Clean/Dirty): ", ["Clean", "Dirty"]),
        "B": ask("Enter status of room B (Clean/Dirty): ", ["Clean", "Dirty"]),
    }
    print(f"\nInitial state: vacuum in {location}, rooms = {world}")
    run_simple_reflex(world, location)
    run_goal_based(world, location)


if __name__ == "__main__":
    main()
