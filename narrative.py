# echoes_of_the_forest.py
# A short narrative game: Echoes of the Forest
# Run: python echoes_of_the_forest.py

import sys
from textwrap import fill

def say(text="", width=78):
    if text:
        print(fill(text, width=width))
    print()

def ask(prompt, choices):
    """
    Prompt the player and return the chosen key.
    choices: list of tuples [(key, description), ...]
    """
    keys = [c[0].lower() for c in choices]
    while True:
        print(fill(prompt, width=78))
        for key, desc in choices:
            print(f"  [{key.upper()}] {desc}")
        choice = input("> ").strip().lower()
        if choice in keys:
            return choice
        say("Please choose a valid option.")

class Game:
    def __init__(self):
        self.name = "Amani"
        self.stats = {
            "science": 0,       # evidence, analysis
            "spirit": 0,        # tradition, ritual empathy
            "trust": 0,         # village trust
            "resolve": 0        # personal determination
        }
        self.flags = {
            "did_ritual": False,
            "took_samples": False,
            "shared_journal": False,
            "found_fungus": False,
            "met_child": False
        }
        self.inv = set()        # items like 'journal', 'leaf', etc.

    # --- helpers ---
    def add(self, **kwargs):
        for k, v in kwargs.items():
            self.stats[k] = self.stats.get(k, 0) + v

    def intro(self):
        say("ECHOES OF THE FOREST")
        say("The matatu drops you at the edge of a misty Kenyan forest village, "
            "the air still wet after a night of rain. You are Amani, a young "
            "botanist returning to your late grandmother’s home after ten years.")
        say("Rumors say the forest is dying. Some whisper of a curse. Others "
            "speak of fungus and drought. Your backpack is light; your heart, less so.")
        self.add(resolve=1)

    def gate(self):
        say("At the village gate, a carved fig trunk leans like an old sentinel. "
            "Wanjiku, the elder, greets you with careful warmth.")
        c = ask("“Child of Nyaru, you return when the forest cries.” Wanjiku studies you. "
                "“Tonight we hold a cleansing by the river. Will you stand with us?”",
                [("a", "Bow and accept the invitation to the cleansing ritual."),
                 ("b", "Gently insist on surveying the soil and water first.")])
        if c == "a":
            self.add(spirit=2, trust=2)
            self.flags["did_ritual"] = True
            say("You agree. Wanjiku’s eyes soften. “Your grandmother would smile.”")
        else:
            self.add(science=2)
            self.stats["trust"] -= 1
            say("You explain your plan to test soil and water. Wanjiku nods, "
                "but the circle of onlookers grows quiet.")

    def house(self):
        say("Grandmother’s house creaks in the wind. Inside, the scent of "
            "dried herbs and old pages lingers.")
        c = ask("On the desk lies a leather-bound journal with your grandmother’s initials.",
                [("a", "Take the journal and leaf through it."),
                 ("b", "Leave it untouched — memories can wait.")])
        if c == "a":
            self.inv.add("journal")
            self.add(resolve=1)
            say("Between pressed ferns you find sketches of leaf blight and a note: "
                "“River listens when we do.”")
        else:
            say("You let the journal rest. The house holds its breath with you.")

        c2 = ask("Outside, a child watches you. “Are you here to fix the trees?”",
                 [("a", "Kneel, introduce yourself, and listen."),
                  ("b", "Smile, excuse yourself — you have tests to run.")])
        if c2 == "a":
            self.flags["met_child"] = True
            self.add(trust=1, spirit=1)
            say("“I’m Amani,” you say. The child points to a hollow by the riverbank "
                "where fish floated belly-up last week.")
        else:
            self.add(science=1)
            say("You promise to help and head toward the river.")

    def riverbank(self):
        say("At the riverbank, foam gathers in sluggish eddies. Leaves on the "
            "nearby mhugaa trees wear pale lesions like moons.")
        c = ask("You crouch with your kit.",
                [("a", "Collect soil and water samples (pH, turbidity, spore traps)."),
                 ("b", "Place an offering — millet and flowers — and hum the river hymn.")])
        if c == "a":
            self.flags["took_samples"] = True
            self.add(science=2, resolve=1)
            say("You label vials and set a spore card in the breeze.")
        else:
            self.flags["did_ritual"] = True
            self.add(spirit=2, trust=1)
            say("You set the offering. The current seems to breathe back at you.")

        if "journal" in self.inv:
            say("A journal margin mentions a fungus thriving in warm, stagnant water, "
                "spread by a damaged sluice upstream.")
        else:
            say("You recall university notes about waterborne blights, but the pattern feels… personal.")

    def village_square(self):
        say("By sunset, lanterns bloom in the square. Wanjiku calls a meeting.")
        c = ask("Villagers debate: “Curse” vs “contamination.” They turn to you.",
                [("a", "Present early findings and ask to inspect the old sluice tonight."),
                 ("b", "Propose a cleansing ritual first to rebuild trust."),
                 ("c", "Keep your thoughts close; request more time.")])
        if c == "a":
            self.add(science=2, trust=1)
            say("You outline a plan: test upstream, repair flow, map lesions.")
        elif c == "b":
            self.flags["did_ritual"] = True
            self.add(spirit=2, trust=2)
            say("Hands join. A low song ripples like wind through grass.")
        else:
            self.add(resolve=1)
            self.stats["trust"] -= 1
            say("Murmurs rise. Wanjiku’s gaze searches your face for an anchor.")

        # Optional: share the journal
        if "journal" in self.inv:
            c2 = ask("Do you share your grandmother’s journal with the villagers?",
                    [("a", "Share it — her words might bridge worlds."),
                     ("b", "Keep it private until you know more.")])
            if c2 == "a":
                self.flags["shared_journal"] = True
                self.add(trust=2, spirit=1)
                say("The drawings circle the fire. Someone hums the river hymn.")
            else:
                self.add(science=1)
                say("You tuck the journal away. Answers first, stories later.")

    def upstream(self):
        say("Night folds over the forest. You and a small group hike upstream. "
            "Crickets stitch the dark. At the old sluice, boards hang crooked. "
            "Stagnant pools glisten like dull eyes.")
        c = ask("What do you do?",
                [("a", "Run tests, scrape biofilm, check flow — document everything."),
                 ("b", "Lead a quiet blessing before touching anything."),
                 ("c", "Do both, in sequence: a blessing, then repairs.")])
        if c == "a":
            self.add(science=3)
            self.stats["trust"] -= 1
            say("You scrape a thin green film. Under the scope: branching hyphae. A fungus.")
            self.flags["found_fungus"] = True
        elif c == "b":
            self.add(spirit=2, trust=1)
            say("The group exhales in unison. You feel steadier together.")
        else:
            self.add(science=2, spirit=2, trust=2)
            self.flags["found_fungus"] = True
            say("You bless the water, then reset the boards. Flow quickens, like a waking vein.")

        # Small repair choice
        c2 = ask("The sluice needs a fix that will change flow patterns:",
                 [("a", "Open fully to flush the stagnant pools quickly."),
                  ("b", "Open partially to avoid shocking the river’s banks.")])
        if c2 == "a":
            self.add(science=1)
            say("A rush tears through. Dead leaves spin away, carrying spores downstream — for now.")
        else:
            self.add(spirit=1, trust=1)
            say("The current deepens gradually, the banks sigh rather than splinter.")

    def epilogue(self):
        s = self.stats
        f = self.flags

        say("Dawn stains the clouds with tangerine. In the square, villagers wait.")
        # Determine ending by simple rules
        harmony = (s["science"] >= 4 and s["spirit"] >= 4 and s["trust"] >= 3 and f["found_fungus"] and f["did_ritual"])
        rational = (s["science"] >= 5 and s["trust"] <= 1 and f["found_fungus"])
        spiritual = (s["spirit"] >= 5 and not f["found_fungus"])
        quiet = not (harmony or rational or spiritual)

        if harmony:
            say("You present the evidence of a waterborne fungus and a plan: "
                "repair the sluice, replant native reeds, rotate livestock access, "
                "and renew the river hymn each new moon. Wanjiku smiles. Children "
                "wade ankle-deep, laughing. Science and story sit side by side.")
            title = "HARMONY ENDING"
        elif rational:
            say("You show slides of hyphae and flow charts. The sluice is repaired, "
                "the blight recedes, but the square is quiet. Some avert their eyes. "
                "The forest heals; the distance stays.")
            title = "RATIONAL ENDING"
        elif spiritual:
            say("The cleansing lasts until the horizon blushes. The village breathes easier. "
                "Leaves gleam—yet the cause remains a whisper. Faith binds the wound, "
                "truth waits in the understory.")
            title = "SPIRITUAL ENDING"
        else:
            say("You offer fragments: notes, hymns, half-repaired boards. The forest will recover slowly, "
                "and so will you. Sometimes returning is the first repair.")
            title = "QUIET ENDING"

        say(f"— {title} —")
        say(f"Stats → Science:{s['science']}  Spirit:{s['spirit']}  Trust:{s['trust']}  Resolve:{s['resolve']}")
        if self.inv:
            say(f"Inventory → {', '.join(sorted(self.inv))}")
        if any(v for v in self.flags.values()):
            flags_on = [k for k, v in self.flags.items() if v]
            say(f"Key choices → {', '.join(flags_on)}")

    def play(self):
        self.intro()
        self.gate()
        self.house()
        self.riverbank()
        self.village_square()
        self.upstream()
        self.epilogue()

def main():
    while True:
        game = Game()
        game.play()
        c = ask("Play again?", [("y", "Yes"), ("n", "No, quit")])
        if c == "n":
            say("Asante. Kwa heri.")
            sys.exit(0)

if __name__ == "__main__":
    main()
