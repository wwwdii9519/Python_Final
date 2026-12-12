# assignment 5 final assignment only creative task!
# Name: Yang Wang
# Collaborators: Evelyn Jiang

# Overview
# For your final assignment, you’ll create a small creative program that uses:

#     1. Python classes
#     2. Inheritance
#     3. At least one mutating structure (like a list that grows, shrinks, stores objects, changes over time, etc.)

# You can make anything — a simulation, a tiny game, an animation, a story generator, a tool, a visual piece,
# a console-based artwork — as long as it expresses you creatively and your code runs without errors.

# You may use any external libraries (examples: rich, pyfiglet, pygame, pillow, numpy, random, etc.).

# This is your creativity assignment — push it, play with it, and make something that feels like you.


# Requirements
# Your final project must include all of the following:
# 1. At least two classes
#     1. One parent class
#     2. One child class that inherits from it

# 2. Attributes and methods
# Your classes should contain:
#     1. At least 3 attributes
#     2. At least 4 methods, including one that modifies a list (add/remove/update items)

# 3. Inheritance that actually does something
# Your child class should:
#     1. Add something new OR
#     2. Change something inherited OR
#     3. Override a method

# 4. A “main program” section that runs
# Your file should:
#     1. Create objects
#     2. Call methods
#     3. Print/animate/output something that shows your system is working

# 5. Creativity
# This is the fun part.
# Pick a theme or concept that excites you. Some ideas:
#     1. A digital pet ecosystem
#     2. A Mortal Kombat–style character creator
#     3. A tiny music sequencer
#     4. A robot graffiti crew
#     5. An emoji-based emotional world
#     6. A mini text adventure

# 6. No errors
# Your code must run start-to-finish without any exceptions.


# Optional Libraries (Totally Allowed)
# You’re encouraged (not required) to explore:
#     1. rich – colored text, animations
#     2. pyfiglet – ASCII art fonts
#     3. pillow – simple images
#     4. pygame – games or visuals
#     5. matplotlib – scientific plot :)) but you can make it fun lol
#     6. numpy – math & scientific but also could do fun stuff :))
#     7. random – procedural choices
# Use them however you like.


# Submission
# Turn in one .py file or a zip folder containing your .py file and any assets.

# Make sure your project:
#     prints something
#     or draws something
#     or animates something
#     or creates interactive output

# Just show that your classes and inheritance are doing real work.
"""
Uber Rush 2: Driver Edition 🚕

You take Uber rides around a small city: pick where you are and where you
want to go. The farther apart they are on the map, the more traffic lights
you hit, and every red light makes your driver angrier.
You get 1-4 dollars of tip money per ride, and after each light you can tip
to calm the driver down. If the driver's anger hits 10, you get kicked out!

Each ride you get a random driver:
    Driver       - a regular driver
    GrumpyDriver - red lights make them 1.5x angrier
    ChillDriver  - red lights bother them less, and tips work double

How this meets the requirements:
    Parent class:   Driver
    Child classes:  GrumpyDriver, ChillDriver (change inherited temper,
                    override react(), calm_down() and __str__())
    Lists that change: Driver.log grows every light,
                       Rider.trips grows every ride

Requires: pip install rich pyfiglet
"""

import random
import time
from pyfiglet import figlet_format
from rich.console import Console
from rich.panel import Panel

console = Console()
MAX_ANGER = 10


class Place:
    """A place on the city map, with an (x, y) position."""

    def __init__(self, emoji, name, x, y):
        self.emoji = emoji
        self.name = name
        self.x = x
        self.y = y

    def lights_to(self, other):
        """Cars can only drive along streets (no diagonals),
        so each block across or up/down is one traffic light."""
        return abs(self.x - other.x) + abs(self.y - other.y)

    def __str__(self):
        return f"{self.emoji} {self.name}"


class Driver:
    """Parent class: a regular Uber driver."""

    def __init__(self, name):
        self.name = name
        self.anger = 0
        self.temper = 1.0   # how much red lights bother this driver
        self.log = []       # a list that grows during the ride

    def get_name(self):
        return self.name

    def get_anger(self):
        return self.anger

    def get_log(self):
        return self.log.copy()

    def wait_at_light(self, seconds):
        """Every 10 seconds adds 1 anger (times temper). Returns how much was added."""
        added = round(seconds / 10 * self.temper, 1)
        self.anger = round(self.anger + added, 1)
        self.log.append(f"🚦 waited {seconds}s, anger +{added}")
        return added

    def calm_down(self, amount):
        """Each dollar of tip takes away 1 anger."""
        self.anger = round(self.anger - amount, 1)
        if self.anger < 0:
            self.anger = 0
        self.log.append(f"💵 got ${amount} tip, anger -{amount}")

    def is_furious(self):
        return self.anger >= MAX_ANGER

    def react(self):
        if self.anger < 4:
            return "Nice day for a drive."
        elif self.anger < 7:
            return "Ugh, these lights..."
        else:
            return "I swear, ONE more red light..."

    def __str__(self):
        return f"🚕 {self.name} (regular driver)"


class GrumpyDriver(Driver):
    """Child class: gets angry faster."""

    def __init__(self, name):
        Driver.__init__(self, name)
        self.temper = 1.5

    def react(self):
        if self.anger < 4:
            return "Don't talk to me."
        elif self.anger < 7:
            return "WHO DESIGNED THESE ROADS?!"
        else:
            return "*honks for 10 seconds straight*"

    def __str__(self):
        return f"😤 {self.name} (grumpy driver: red lights hit 1.5x harder)"


class ChillDriver(Driver):
    """Child class: gets angry slower, and loves tips."""

    def __init__(self, name):
        Driver.__init__(self, name)
        self.temper = 0.6

    def calm_down(self, amount):
        """Tips work double on a chill driver."""
        Driver.calm_down(self, amount * 2)

    def react(self):
        if self.anger < 4:
            return "No rush, friend. 🎶"
        elif self.anger < 7:
            return "Deep breaths... deep breaths."
        else:
            return "Even I have limits, man."

    def __str__(self):
        return f"😎 {self.name} (chill driver: slow to anger, tips count double)"


class Rider:
    """The player."""

    def __init__(self):
        self.tips = 0
        self.location = None   # where the rider is now (None = not picked yet)
        self.trips = []        # a list that grows every ride

    def new_ride(self):
        self.tips = random.randint(1, 4)

    def get_location(self):
        return self.location

    def set_location(self, place):
        self.location = place

    def get_tips(self):
        return self.tips

    def show_tips(self):
        if self.tips == 0:
            return "(no cash)"
        return "💵" * self.tips

    def pay(self, amount):
        self.tips -= amount

    def add_trip(self, start, end, driver, arrived):
        if arrived:
            result = "✅ arrived"
        else:
            result = "❌ kicked out"
        self.trips.append(f"{start} ➜ {end} with {driver.get_name()}: {result}")

    def get_trips(self):
        return self.trips.copy()


def make_driver():
    name = random.choice(["Mike", "Sofia", "Kenji", "Dana", "Luis", "Priya"])
    kind = random.randint(1, 3)
    if kind == 1:
        return Driver(name)
    elif kind == 2:
        return GrumpyDriver(name)
    else:
        return ChillDriver(name)


def print_anger_bar(driver):
    """Like the HP bar from the Pokemon script, but for anger."""
    ratio = driver.get_anger() / MAX_ANGER
    if ratio > 1:
        ratio = 1
    bar_length = int(ratio * 20)

    if ratio < 0.5:
        color = "green"
    elif ratio < 0.8:
        color = "yellow"
    else:
        color = "red"

    filled = "█" * bar_length
    empty = "░" * (20 - bar_length)
    console.print(
        f"   😡 [bold white]{driver.get_name()}'s anger:[/] "
        f"[{color}]{filled}{empty}[/] ({driver.get_anger()}/{MAX_ANGER})"
    )


def show_places(places):
    console.print("\n[bold]📍 Places in the city:[/]\n")
    for i in range(len(places)):
        console.print(f"  {i + 1}. {places[i]}")
    print()


def choose_place(places, label, not_allowed=None):
    """Let the player type a number for one place.
    not_allowed is a place that can't be picked (so start and end are different)."""
    ok = [str(i) for i in range(1, len(places) + 1)]
    while True:
        choice = input(f"{label}: ")
        if choice not in ok:
            console.print(f"❌ Please enter a number from 1 to {len(places)}.")
        elif places[int(choice) - 1] == not_allowed:
            console.print("❌ You're already there! Pick a different place.")
        else:
            return places[int(choice) - 1]


def red_light(seconds):
    """A fast countdown so it feels like waiting, without really waiting."""
    if seconds == 0:
        console.print("   🟢 Green light! No waiting.")
        return
    for s in range(seconds, 0, -1):
        print(f"\r   🔴 Red light... {s} s  ", end="")
        time.sleep(0.05)
    print(f"\r   🟢 GO! You waited {seconds} seconds.")


def ask_tip(rider):
    if rider.get_tips() == 0:
        console.print("   You have no cash left to tip. 🫠")
        return 0

    ok = [str(i) for i in range(rider.get_tips() + 1)]
    amount = input(f"   Tip the driver to calm them down? (0-{rider.get_tips()}): ")
    while amount not in ok:
        amount = input(f"   ❌ Please enter a number from 0 to {rider.get_tips()}: ")
    return int(amount)


def play_ride(rider, places):
    """One full ride. Returns True if you arrive, False if you get kicked out."""
    driver = make_driver()
    rider.new_ride()
    show_places(places)
    if rider.get_location() == None:
        start = choose_place(places, "From")
    else:
        start = rider.get_location()
        console.print(f"From: {start}")
    end = choose_place(places, "To", start)
    lights = start.lights_to(end)

    console.print(Panel(
        f"📍 {start}  ➜  {end}\n"
        f"🚦 Traffic lights: ???\n"
        f"🚕 Your driver: {driver}\n"
        f"💵 Your tip money: {rider.show_tips()}",
        title="Trip Info", style="bold yellow", expand=False
    ))
    input("Press Enter to start the ride...")

    arrived = True
    for light in range(1, lights + 1):
        console.print(Panel(f"🚦 Traffic light {light}", style="bold purple", expand=False))

        seconds = random.randint(0, 30)
        red_light(seconds)
        added = driver.wait_at_light(seconds)
        console.print(f"   {driver.get_name()}'s anger +{added}")
        print_anger_bar(driver)
        console.print(f'   🗣️  "{driver.react()}"')

        if driver.is_furious():
            arrived = False
            break

        console.print(f"   💵 Your cash: {rider.show_tips()}")
        amount = ask_tip(rider)
        if amount > 0:
            rider.pay(amount)
            driver.calm_down(amount)
            console.print(f"   You tipped ${amount}. {driver.get_name()} calms down a bit. 😌")
            print_anger_bar(driver)
        print()

    if arrived:
        ending = figlet_format("ARRIVED!", font="slant")
        console.print(f"[bold green]{ending}[/]")
        console.print(f"You made it to {end} after {lights} traffic light(s)!")
        rider.set_location(end)
    else:
        ending = figlet_format("KICKED OUT!", font="slant")
        console.print(f"[bold red]{ending}[/]")
        console.print(f"{driver.get_name()} lost it and kicked you out of the car. 🚪💨")
        console.print("You're stranded somewhere in the city... you'll pick where to start next time.")
        rider.set_location(None)

    console.print("\n[bold]📋 Ride log:[/]")
    for entry in driver.get_log():
        console.print(f"   {entry}")

    rider.add_trip(start, end, driver, arrived)
    return arrived


# === MAIN PROGRAM ===
def main():
    title = figlet_format("UBER RUSH", font="slant")
    console.print(f"[bold cyan]{title}[/]")
    console.print("[bold yellow]Driver Edition: every driver has a different temper![/]")

    # City map (x across, y up). Lights between two places = blocks across + blocks up/down.
    #   y
    #   3  🏫           🏭
    #   2      🏥
    #   1  🏦      🏪
    #   0      🏤       🏨
    #      0   1   2   3   x
    places = [
        Place("🏦", "Bank", 0, 1),
        Place("🏥", "Hospital", 1, 2),
        Place("🏨", "Hotel", 3, 0),
        Place("🏤", "Post Office", 1, 0),
        Place("🏪", "Store", 2, 1),
        Place("🏫", "School", 0, 3),
        Place("🏭", "Factory", 3, 3),
    ]

    rider = Rider()
    again = "y"
    while again == "y":
        play_ride(rider, places)
        again = input("\nTake another ride? (y/n): ").strip().lower()
        while again != "y" and again != "n":
            again = input("❌ Please type y or n: ").strip().lower()

    trips = rider.get_trips()
    console.print(Panel("\n".join(trips), title="🧾 Your Ride History",
                        style="bold cyan", expand=False))
    wins = 0
    for t in trips:
        if "arrived" in t:
            wins += 1
    console.print(f"You arrived safely on {wins} out of {len(trips)} ride(s). Thanks for riding! 👋")


if __name__ == "__main__":
    main()
