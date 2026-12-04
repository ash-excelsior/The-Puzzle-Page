import random
import pygame

clue_bank = {
    "PYTHON": "Language named for a comedy troupe",
    "CODE": "What programmers write",
    "CLASS": "Blueprint for creating objects",
    "EDITOR": "Program you type code in",
    "ITEM": "One entry in a list",
    "SORT": "Put a list in order",
    "FROM": "Keyword used with import",
    "FOR": "Loop keyword",
    "ERROR": "What you get when code breaks",
    "LOOP": "Repeats a block of code",
    "LIST": "Ordered collection in Python",
    "DICT": "Key and value collection",
    "STRING": "Text data type",
    "INTEGER": "Whole number type",
    "FLOAT": "Number with a decimal point",
    "BUG": "Mistake in a program",
    "DEBUG": "Hunt down and fix errors",
    "IMPORT": "Bring in a module",
    "PRINT": "Show text on the screen",
    "INPUT": "Read text typed by the user",
    "TRUE": "Opposite of false",
    "FALSE": "Opposite of true",
    "NONE": "Python's nothing value",
    "WHILE": "Loop that runs on a condition",
    "BREAK": "Exit a loop early",
    "RETURN": "Send a value back from a function",
    "DEF": "Starts a function",
    "SCRIPT": "A simple program file",
    "PIXEL": "One dot on the screen",
    "SPRITE": "Moving image in a game",
    "SCORE": "Points earned in a game",
    "LEVEL": "Stage of a game",
    "FRAME": "One picture in an animation",
    "EVENT": "A click or key press",
    "LOGIC": "Reasoning behind a program",
    "TUPLE": "Unchangeable sequence",
    "INDEX": "Position number in a list",
    "SYNTAX": "Rules for how code is written",
    "MODULE": "File of reusable code",
    "RANDOM": "Library for shuffling and picking",
    "GAME": "What you're making with pygame",
    "MOUSE": "Pointing device",
    "RUN": "Start a program",
    "APP": "Short for application",
    "TEST": "Check that code works",
    "DATA": "Information a program uses",
    "NAME": "Label for a variable",
    "LINE": "One row of code",
    "ORBIT": "Curved path of a celestial body around a star or planet",
    "GALAXY": "Massive system of millions or billions of stars",
    "NEBULA": "Interstellar cloud of dust, hydrogen, and helium",
    "ASTEROID": "Rocky object orbiting the Sun, smaller than a planet",
    "COMET": "Icy small solar system body with a tail when near the Sun",
    "PULSAR": "Highly magnetized rotating neutron star emitting radiation",
    "QUASAR": "Extremely luminous active galactic nucleus",
    "ECLIPSE": "An obscuring of the light from one celestial body by another",
    "GRAVITY": "Universal force pulling objects toward one another",
    "COSMOS": "The universe seen as a well-ordered whole",
    "METEOR": "Streak of light caused by a space rock burning up in atmosphere",
    "ZENITH": "Point in the sky directly above an observer",
    "HORIZON": "Line at which the earth's surface and the sky appear to meet",
    "SPUTNIK": "First artificial Earth satellite, launched in 1957",
    "APOLLO": "NASA program that landed the first humans on the Moon",
    "VOYAGER": "Twin space probes launched in 1977 to explore outer planets",
    "SATURN": "Sixth planet from the Sun, known for its extensive ring system",
    "JUPITER": "Largest planet in our solar system",
    "MERCURY": "Smallest planet in the solar system, closest to the Sun",
    "NEPTUNE": "Eighth and farthest-known solar planet from the Sun",
    "VACUUM": "Space entirely devoid of matter",
    "PLASMA": "State of matter consisting of free-charged ions and electrons",
    "TETHER": "Cable connecting an astronaut or payload to a spacecraft",
    "LAUNCH": "Set a rocket or spacecraft in motion",
    "BOOSTER": "Rocket engine used to provide extra thrust during lift-off",
    "CAPSULE": "Detachable section of a rocket serving as a crew cabin",
    "SHUTTLE": "Reusable vehicle designed to transport people/cargo into space",
    "STATION": "Large spacecraft in orbit housing crew for scientific research",
    "PILOT": "Person operating the flight controls of a craft",
    "OXYGEN": "Essential life-support gas carried on crewed space missions",
    "CRATER": "Bowl-shaped depression formed by impact",
    "COSMIC": "Relating to the universe or outer space",
    "STELLAR": "Relating to a star or stars",
    "AURORA": "Natural light display in Earth's sky, like the Northern Lights",
    "PLANET": "Celestial body orbiting a star, large enough to clear its path",
    "MOON": "Natural satellite orbiting a planet",
    "SOLAR": "Relating to or determined by the Sun",
    "LUNAR": "Relating to or determined by the Moon",
    "ROVER": "Motorized vehicle designed to explore extraterrestrial surfaces",
    "PROBE": "Unmanned device sent into space to gather information",
    "RADAR": "System detecting distance and velocity of objects via radio waves",
    "PHOTON": "Particle representing a quantum of light",
    "METEORITE": "Meteoroid that survives passage through atmosphere and lands",
    "SATELLITE": "Artificial body placed in orbit round the Earth or Moon",
    "SUPERNOVA": "Powerful and luminous explosion of a star",
    "TITAN": "Largest moon of Saturn, known for dense atmosphere",
    "APOGEE": "Highest or farthest point in an orbit around Earth",
    "PERIGEE": "Point in an orbit closest to the central body",
    "PARALLAX": "Displacement in apparent position of an object viewed along two lines",
    "EQUINOX": "Time when day and night are of equal length",
    "PHARAOH": "Ruler in ancient Egypt",
    "PYRAMID": "Monumental stone structure with triangular sides meeting at a point",
    "SPHINX": "Mythical creature with the body of a lion and head of a human",
    "ORACLE": "Priest or priestess acting as a medium for divine guidance",
    "OLYMPUS": "Mountain home of the twelve main Greek gods",
    "PANTHEON": "Temple dedicated to all the gods of a religion",
    "CENTAUR": "Mythical creature with human upper body and horse lower body",
    "PEGASUS": "Winged horse born from Medusa's neck in Greek myth",
    "DYNASTY": "Line of hereditary rulers of a country",
    "EMPIRE": "Group of states or countries ruled over by a single monarch",
    "CAESAR": "Title given to Roman emperors",
    "SENATE": "Governing assembly in ancient Rome",
    "GLADIATOR": "Armed combatant who entertained audiences in ancient Rome",
    "COLOSSEUM": "Vast oval amphitheater built in Rome under the Flavian dynasty",
    "MYTH": "Traditional story concerning early history or explaining natural phenomena",
    "LEGEND": "Traditional story popular of historical events, often unverified",
    "ODYSSEY": "Long, eventful journey described by Homer",
    "TROJAN": "Related to the ancient city of Troy",
    "SPARTA": "Ancient Greek city-state famous for military discipline",
    "ATHENS": "Ancient Greek city-state known as birthplace of democracy",
    "PERSIA": "Ancient empire centered in modern-day Iran",
    "BABYLON": "Mesopotamian city famous for its Hanging Gardens",
    "SUMERIA": "Earliest known civilization in the historical region of southern Mesopotamia",
    "PAPYRUS": "Material prepared in ancient Egypt from a water reed for writing",
    "SCROLL": "Roll of parchment or paper for writing or painting",
    "HIEROGLYPH": "Picture of an object representing a word, syllable, or sound",
    "ARTIFACT": "Object made by a human being, typically of cultural interest",
    "RELIC": "Object surviving from an earlier time, especially of sacred interest",
    "TEMPLE": "Building devoted to the worship of a god or gods",
    "ALTAR": "Raised structure on which sacrifices or offerings are made",
    "PRIEST": "Person who performs religious ceremonies in ancient religions",
    "DEITY": "God or goddess in a polytheistic religion",
    "MONARCH": "Sovereign head of state, such as a king or queen",
    "LEGION": "Vast unit of 3,000 to 6,000 men in the ancient Roman army",
    "CHARIOT": "Two-wheeled horse-drawn vehicle used in ancient warfare",
    "SHIELD": "Broad piece of armor held to intercept weapons",
    "HELMET": "Protective head covering worn by soldiers",
    "ARMOR": "Metal or leather body covering worn to resist weapons",
    "SPEAR": "Weapon with a pointed tip on a long shaft",
    "SWORD": "Long edged weapon used for thrusting or striking",
    "LAUREL": "Wreath of foliage worn as emblem of victory or honor",
    "CROWN": "Circular ornamental headset worn by a monarch",
    "SCEPTER": "Ornamental staff carried by a ruler on ceremonial occasions",
    "THRONE": "Ceremonial chair occupied by a monarch or deity",
    "NOMAD": "Member of a people having no permanent abode",
    "ANVIL": "Heavy iron block upon which metal is shaped",
    "FORGE": "Workshop where metals are heated and hammered into shape",
    "MINOTAUR": "Mythological monster with head of a bull and body of a man",
    "HYDRA": "Serpent-like water monster with many heads in Greek mythology",
    "RESPAWN": "Reappear in the game world after dying",
    "AVATAR": "Player's graphical representation in a virtual world",
    "LOOT": "Items, weapons, or currency collected by players",
    "BOSS": "Major antagonist or powerful enemy character at the end of a level",
    "BUFF": "Temporary enhancement to a character's stats or abilities",
    "NERF": "Deliberate weakening of a character, weapon, or mechanic",
    "AGRO": "Level of hostility or attention drawn from enemies",
    "GRINDING": "Repeating repetitive tasks to gain experience or items",
    "SPEEDRUN": "Playing a game as fast as possible from start to finish",
    "QUEST": "Mission or task assigned to the player for progression",
    "NPC": "Non-player character controlled by the game's AI",
    "PVP": "Player versus player combat mode",
    "PVE": "Player versus environment gameplay",
    "HUD": "Heads-up display showing health, map, and status bars",
    "COMBO": "Sequence of rapid attacks or actions yielding bonus effects",
    "SANDBOX": "Game style offering open world exploration and creative freedom",
    "MANA": "Magical energy resource used to cast spells",
    "XP": "Experience points earned to level up",
    "GLITCH": "Unintended error or bug in game code",
    "LAG": "Delay between player input and game action response",
    "CHECKPOINT": "Saved point in the game where players restart upon death",
    "LOADOUT": "Selection of weapons and equipment carried into a match",
    "CRAFTING": "Combining materials to create new items or gear",
    "META": "Most effective tactics available determined by community strategy",
    "STUN": "Temporary incapacitation preventing character movement or action",
    "HEALER": "Support role focused on restoring health to allies",
    "TANK": "Character class built to absorb heavy damage for the team",
    "DPS": "Damage per second, or a character specialized in dealing damage",
    "STEALTH": "Moving unseen to avoid enemy detection",
    "PATCH": "Software update fixing bugs or balancing gameplay",
    "EMOTE": "Expressive animation or gesture performed by an avatar",
    "WARP": "Instantly moving from one location to another",
    "COOP": "Cooperative multiplayer mode where players team up",
    "ROSTER": "List of available playable characters or units",
    "SAVEFILE": "Stored data capturing current game progress",
    "CUTSCENE": "Non-interactive cinematic sequence advancing the story",
    "HITBOX": "Invisible boundary defining where collision or damage registers",
    "MAGE": "Spellcasting character class with high magic damage",
    "WEAPON": "Tool or instrument used to attack enemies",
    "TUTORIAL": "Introductory guide teaching core game mechanics",
    "RAID": "Large-scale cooperative mission for multiple players",
    "MATCHMAKING": "System pairing players together for online matches",
    "ACHIEVEMENT": "Milestones or challenges completed for special rewards",
    "PING": "Network latency or a visual marker placed on a map",
    "SPAWN": "Point where characters or enemies appear in the world",
    "SKIN": "Alternative cosmetic appearance for a character or weapon",
    "HEALTH": "Numeric value representing a character's life force",
    "AMMO": "Ammunition resource required to fire ranged weapons",
    "CRIT": "Critical hit dealing extra damage",
    "LOBBY": "Waiting room where players gather before a match starts",
    "SERVER": "Host computer managing online multiplayer sessions",
    "PORT": "Transferring a game from one platform to another",
    "MOD": "User-created modification changing game content",
    "WAVE": "Sequential attack of enemies in survival modes",
    "RANK": "Tier or level reflecting competitive skill",
    "ZONE": "Distinct region or area within a game world",
    "BURST": "Sudden surge of high damage output",
    "CC": "Crowd control status effects like freeze or stun",
    "AOE": "Area of effect damage affecting multiple targets",
    "LOOTER": "Genre focused primarily on collecting item drops",
    "BOUNTY": "Special target mission for a reward",
    "ARENA": "Enclosed map designed specifically for combat",
    "INITIATIVE": "Roll determining the order of combat turns",
    "ARMORCLASS": "Stat measuring how hard it is to hit a character",
    "PROFICIENCY": "Bonus added to skills a character is trained in",
    "DUNGEONMASTER": "Game runner who referees rules and narrates the story",
    "HOMEBREW": "Custom rules, monsters, or campaigns created by players",
    "MULTICLASS": "Taking levels in multiple character classes",
    "SAVINGTHROW": "Roll made to avoid or mitigate hazardous effects",
    "ABILITYCHECK": "Roll using a stat to determine success on an action",
    "CRITICALHIT": "Maximum possible success on a d20 roll, doubling damage",
    "NATURALONE": "Automatic failure on a d20 roll",
    "ADVANTAGE": "Rolling two d20s and taking the higher result",
    "DISADVANTAGE": "Rolling two d20s and taking the lower result",
    "HITPOINTS": "Measure of a character's health and life force",
    "SPELLSLOT": "Resource consumed to cast magical spells of various levels",
    "CONCENTRATION": "Maintaining focus to keep a spell active",
    "ALIGNMENT": "Character's moral and ethical classification",
    "BACKGROUND": "Character's origin story and past profession",
    "FEAT": "Special talent or capability providing unique benefits",
    "WIZARD": "Intelligent spellcaster drawing power from scholarly study",
    "CLERIC": "Divine spellcaster devoted to a deity",
    "PALADIN": "Holy warrior bound by a sacred oath",
    "BARBARIAN": "Fierce warrior drawing strength from primal rage",
    "BARD": "Musical performer utilizing magical arts and inspiration",
    "DRUID": "Nature priest capable of shapechanging",
    "MONK": "Martial artist channeling inner spiritual energy",
    "RANGER": "Wilderness tracker skilled in ranged combat and survival",
    "SORCERER": "Magic user born with innate mystical bloodline",
    "WARLOCK": "Spellcaster bound by a pact with an otherworldly patron",
    "FIGHTER": "Versatile weapon master skilled in all forms of combat",
    "ROGUE": "Cunning expert in stealth, traps, and deception",
    "BEHOLDER": "Iconic floating aberration with many magical eyestalks",
    "MIMIC": "Monstrosity disguised as an ordinary object like a chest",
    "LICH": "Undead spellcaster who achieved immortality through dark arts",
    "DRAGON": "Massive mythical reptile breathing elemental fire or ice",
    "GOBLIN": "Small, mischievous humanoid often found in caves",
    "ORC": "Aggressive tribal humanoid warrior",
    "TIEFLING": "Humanoid with demonic or infernal heritage",
    "ELF": "Graceful humanoid with keen senses and long life",
    "DWARF": "Stout, sturdy subterranean humanoid known for craftsmanship",
    "HALFLING": "Small, lucky humanoid fond of comfort and stealth",
    "TAVERN": "Common gathering place where adventures usually begin",
    "CAMPAIGN": "Extended story arc spanning multiple gaming sessions",
    "PARTY": "Group of adventurers traveling together",
    "WAND": "Slender wooden focus used to channel magic",
    "TRINKET": "Small item of little actual value but great flavor",
    "ENCUMBRANCE": "Rule measuring weight limits carried by a character",
    "RESTING": "Period of downtime to recover hit points and abilities",
    "EXPERIENCE": "Points earned to advance character level",
    "INSPIRATION": "Reward given by the DM for good roleplay",
    "PASSIVE": "Stat representing constant perception without rolling",
    "SPEED": "Distance a character can move on their turn",
    "SENSES": "Abilities regarding darkvision, perception, and awareness",
    "POTION": "Consumable magical liquid providing healing or buffs",
    "AMULET": "Magical jewelry worn for protection or bonuses",
    "MAP": "Cartography tool used to navigate dangerous dungeons",
    "CHEST": "Locked container holding treasure and loot",
    "TRAP": "Hidden hazard designed to surprise explorers",
    "DOOR": "Barrier often locked or magically sealed in a dungeon",
    "KEY": "Item required to unlock specific doors or chests",
    "TORCH": "Handheld light source required in dark dungeons",
    "RATION": "Preserved food necessary for wilderness survival",
    "BEDROLL": "Sleeping gear used during outdoor rests",
    "ROPE": "Essential exploration tool for climbing and binding",
    "SACK": "Simple container used to haul heavy gear",
    "GOLD": "Standard currency coin used in commerce",
    "GEM": "Valuable precious stone used as portable wealth",
    "COIN": "Small metallic currency piece",
    "VAULT": "Secure underground room guarding high-value treasures",
    "TOMB": "Ancient burial site teeming with undead monsters",
    "CRYPT": "Underground chamber beneath a temple or graveyard",
    "DEATH": "Unfortunate event requiring resurrection magic"
}

max_rows, max_cols = 13, 15
min_words, max_words = 7, 15

def _fit(cells, dirs, word, start, d):
    dr, dc = (0, 1) if d == "A" else (1, 0)
    r0, c0 = start
    end = (r0 + len(word) * dr, c0 + len(word) * dc)
    if (r0 - dr, c0 - dc) in cells or end in cells:
        return 0
    crossings = 0
    for i, ch in enumerate(word):
        cell = (r0 + i * dr, c0 + i * dc)
        if cell in cells:
            if cells[cell] != ch or d in dirs[cell]:
                return 0
            crossings += 1
        else:
            if (cell[0] + dc, cell[1] + dr) in cells or (cell[0] - dc, cell[1] - dr) in cells:
                return 0
    if crossings == 0:
        return 0
    rows = [r for r, c in cells] + [r0, r0 + (len(word) - 1) * dr]
    cols = [c for r, c in cells] + [c0, c0 + (len(word) - 1) * dc]
    if max(rows) - min(rows) + 1 > max_rows or max(cols) - min(cols) + 1 > max_cols:
        return 0
    return crossings

def _build_once():
    words = list(clue_bank)
    by_letter = {}
    for w in words:
        for i, ch in enumerate(w):
            by_letter.setdefault(ch, []).append((w, i))

    cells, dirs = {}, {}

    def place(word, start, d):
        dr, dc = (0, 1) if d == "A" else (1, 0)
        for i, ch in enumerate(word):
            cell = (start[0] + i * dr, start[1] + i * dc)
            cells[cell] = ch
            dirs.setdefault(cell, set()).add(d)

    first = random.choice([w for w in words if 4 <= len(w) <= max_cols])
    place(first, (0, 0), "A")
    used = {first}

    while len(used) < max_words:
        options = []
        for (r, c), ch in cells.items():
            for w, i in by_letter.get(ch, []):
                if w in used:
                    continue
                for d in "AD":
                    if d in dirs[(r, c)]:
                        continue
                    dr, dc = (0, 1) if d == "A" else (1, 0)
                    start = (r - i * dr, c - i * dc)
                    crossings = _fit(cells, dirs, w, start, d)
                    if crossings:
                        options.append((crossings, w, start, d))
        if not options:
            break
        _, w, start, d = random.choices(options, weights=[o[0] ** 2 for o in options])[0]
        place(w, start, d)
        used.add(w)
    return cells, used

def generate_puzzle():
    best = None
    for _ in range(80):
        cells, used = _build_once()
        if best is None or len(used) > best[1]:
            best = (cells, len(used))
        if len(used) >= min_words:
            break
    cells = best[0]
    r0, r1 = min(r for r, c in cells), max(r for r, c in cells)
    c0, c1 = min(c for r, c in cells), max(c for r, c in cells)
    return ["".join(cells.get((r, c), ".") for c in range(c0, c1 + 1))
            for r in range(r0, r1 + 1)]

cell_size = 32
corn_x, corn_y = 160, 220
BG = (30, 33, 43)
text_c = (0, 0, 0)
muted_c = (114, 118, 133)
accent_c = (130, 107, 156)
solved_c = (80, 190, 130)
cell_bg = (245, 245, 250)
cell_active = (190, 215, 255)
cell_selected = (255, 224, 120)
cell_wrong = (255, 160, 160)
cell_solved = (170, 225, 190)
border_c = (60, 65, 85)
ink_c = (30, 33, 43)
clue_hl = (197, 160, 237)

class Crossword:
    def __init__(self, title="Crossword"):
        self.big_font = pygame.font.Font("Berylium Bd.otf", 40)
        self.letter_font = pygame.font.Font("Berylium Rg.otf", 28)
        self.number_font = pygame.font.Font("Berylium Rg It.otf", 13)
        self.head_font = pygame.font.Font("Berylium Bd.otf", 30)
        self.sub_font = pygame.font.Font("Berylium Rg.otf", 25)
        self.clue_font = pygame.font.Font("Berylium Rg.otf", 20)
        self.small = pygame.font.Font("Berylium Rg.otf", 18)

        self.clue_rects = []
        self.popup_buttons = []
        self.new_puzzle()

    def new_puzzle(self):
        grid = generate_puzzle()
        self.rows = len(grid)
        self.cols = max(len(row) for row in grid)
        self.solution = {(r, c): ch
                         for r, row in enumerate(grid)
                         for c, ch in enumerate(row) if ch != "."}
        self.build_entries()
        self.clues = {key: clue_bank["".join(self.solution[c] for c in cells)]
                      for key, cells in self.entries.items()}

        self.letters = {cell: "" for cell in self.solution}
        first = min(self.entries)
        self.sel = self.entries[first][0]
        self.direction = first[1]
        self.show_wrong = False
        self.solved = False
        self.show_popup = False
        self.elapsed = 0.0

    def save_state(self):
        if self.solved:
            return None
        grid = ["".join(self.solution.get((r, c), ".") for c in range(self.cols)) for r in range(self.rows)]
        typed = ["".join((self.letters[(r, c)] or " ") if (r, c) in self.solution else "."
                         for c in range(self.cols)) for r in range(self.rows)]
        return {"grid": grid, "typed": typed, "sel": list(self.sel),
                "direction": self.direction, "elapsed": self.elapsed}

    def load_state(self, data):
        grid = data["grid"]
        self.rows = len(grid)
        self.cols = max(len(row) for row in grid)
        self.solution = {(r, c): ch for r, row in enumerate(grid)
                         for c, ch in enumerate(row) if ch != "."}
        self.build_entries()
        self.clues = {key: clue_bank["".join(self.solution[c] for c in cells)]
                      for key, cells in self.entries.items()}
        self.letters = {cell: "" for cell in self.solution}
        for r, row in enumerate(data["typed"]):
            for c, ch in enumerate(row):
                if (r, c) in self.letters and ch not in " .":
                    self.letters[(r, c)] = ch
        self.sel = tuple(data["sel"])
        if self.sel not in self.solution:
            raise ValueError("saved square isn't in the puzzle")
        self.direction = data["direction"]
        self.fix_direction()
        self.elapsed = data["elapsed"]
        self.show_wrong = False
        self.solved = False
        self.show_popup = False

    def build_entries(self):
        self.numbers = {}
        self.entries = {}
        self.across_of = {}
        self.down_of = {}
        n = 0
        for r in range(self.rows):
            for c in range(self.cols):
                if (r, c) not in self.solution:
                    continue
                starts_across = (r, c - 1) not in self.solution and (r, c + 1) in self.solution
                starts_down = (r - 1, c) not in self.solution and (r + 1, c) in self.solution
                if not (starts_across or starts_down):
                    continue
                n += 1
                self.numbers[(r, c)] = n
                if starts_across:
                    cells, cc = [], c
                    while (r, cc) in self.solution:
                        cells.append((r, cc))
                        cc += 1
                    self.entries[(n, "A")] = cells
                    for cell in cells:
                        self.across_of[cell] = (n, "A")
                if starts_down:
                    cells, rr = [], r
                    while (rr, c) in self.solution:
                        cells.append((rr, c))
                        rr += 1
                    self.entries[(n, "D")] = cells
                    for cell in cells:
                        self.down_of[cell] = (n, "D")

    def other(self):
        return "D" if self.direction == "A" else "A"

    def word_key(self, cell, direction):
        return (self.across_of if direction == "A" else self.down_of).get(cell)

    def current_key(self):
        return self.word_key(self.sel, self.direction)

    def fix_direction(self):
        if self.current_key() is None:
            self.direction = self.other()

    def toggle_direction(self):
        if self.word_key(self.sel, self.other()) is not None:
            self.direction = self.other()

    def select(self, cell):
        if cell == self.sel:
            self.toggle_direction()
        else:
            self.sel = cell
            self.fix_direction()

    def move_in_word(self, delta):
        cells = self.entries[self.current_key()]
        j = cells.index(self.sel) + delta
        if 0 <= j < len(cells):
            self.sel = cells[j]

    def arrow(self, dr, dc):
        r, c = self.sel
        while True:
            r, c = r + dr, c + dc
            if not (0 <= r < self.rows and 0 <= c < self.cols):
                return
            if (r, c) in self.solution:
                self.sel = (r, c)
                self.direction = "A" if dr == 0 else "D"
                self.fix_direction()
                return

    def cell_at(self, pos):
        c = (pos[0] - corn_x) // cell_size
        r = (pos[1] - corn_y) // cell_size
        return (r, c) if (r, c) in self.solution else None

    def check_solved(self):
        was_solved = self.solved
        self.solved = all(self.letters[c] == self.solution[c] for c in self.solution)
        if self.solved and not was_solved:
            self.show_popup = True

    def handle_event(self, event):
        if self.show_popup:
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for rect, action in self.popup_buttons:
                    if rect.collidepoint(event.pos):
                        if action == "new":
                            self.new_puzzle()
                        else:
                            self.show_popup = False
            elif event.type == pygame.KEYDOWN:
                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_F2):
                    self.new_puzzle()
            return

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            for rect, key in self.clue_rects:
                if rect.collidepoint(event.pos):
                    self.direction = key[1]
                    self.sel = self.entries[key][0]
                    return
            cell = self.cell_at(event.pos)
            if cell:
                self.select(cell)

        elif event.type == pygame.KEYDOWN:
            key = event.key
            if key == pygame.K_LEFT:
                self.arrow(0, -1)
            elif key == pygame.K_RIGHT:
                self.arrow(0, 1)
            elif key == pygame.K_UP:
                self.arrow(-1, 0)
            elif key == pygame.K_DOWN:
                self.arrow(1, 0)
            elif key in (pygame.K_TAB, pygame.K_SPACE):
                self.toggle_direction()
            elif key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.show_wrong = True
            elif key == pygame.K_F2:
                self.new_puzzle()
            elif self.solved:
                return
            elif key == pygame.K_F1:
                self.letters[self.sel] = self.solution[self.sel]
                self.move_in_word(1)
                self.check_solved()
            elif key == pygame.K_BACKSPACE:
                self.show_wrong = False
                if not self.letters[self.sel]:
                    self.move_in_word(-1)
                self.letters[self.sel] = ""
            elif len(event.unicode) == 1 and event.unicode.isascii() and event.unicode.isalpha():
                self.show_wrong = False
                self.letters[self.sel] = event.unicode.upper()
                self.check_solved()
                self.move_in_word(1)

    def update(self, dt):
        if not self.solved:
            self.elapsed += dt

    def draw(self, screen):
        w, h = screen.get_size()
        active_key = self.current_key()
        active_cells = set(self.entries[active_key])

        for (r, c), answer in self.solution.items():
            rect = pygame.Rect(corn_x + c * cell_size, corn_y + r * cell_size, cell_size, cell_size)
            letter = self.letters[(r, c)]
            if self.solved:
                color = cell_solved
            elif (r, c) == self.sel:
                color = cell_selected
            elif self.show_wrong and letter and letter != answer:
                color = cell_wrong
            elif (r, c) in active_cells:
                color = cell_active
            else:
                color = cell_bg
            pygame.draw.rect(screen, color, rect)
            pygame.draw.rect(screen, border_c, rect, 1)
            if (r, c) in self.numbers:
                num = self.number_font.render(str(self.numbers[(r, c)]), True, ink_c)
                screen.blit(num, (rect.x + 2, rect.y + 2))
            if letter:
                text = self.letter_font.render(letter, True, ink_c)
                screen.blit(text, text.get_rect(center=(rect.centerx, rect.centery + 1)))

        self.clue_rects = []
        px = corn_x + self.cols * cell_size + 40
        pw = w - px - 20
        y = corn_y
        for label, direction in (("ACROSS", "A"), ("DOWN", "D")):
            screen.blit(self.head_font.render(label, True, accent_c), (px, y))
            y += 35
            for key in [k for k in sorted(self.entries) if k[1] == direction]:
                clue = self.clue_font.render(f"{key[0]}. {self.clues[key]}", True, text_c)
                row_rect = pygame.Rect(px - 8, y - 3, pw, 30)
                if key == active_key:
                    highlight = pygame.Rect(px - 8, y - 3, clue.get_width() + 16, 25)
                    pygame.draw.rect(screen, clue_hl, highlight, border_radius=6)
                screen.blit(clue, (px, y))
                self.clue_rects.append((row_rect, key))
                y += 25
            y += 18

        line1 = "Type letters  |  Tab: switch direction  |  Arrows: move"
        line2 = "Enter: check  |  F1: hint  |  F2: new puzzle  |  Esc: back"
        screen.blit(self.small.render(line1, True, muted_c), (25, h - 62))
        screen.blit(self.small.render(line2, True, muted_c), (25, h - 36))

        if self.show_popup:
            self.draw_popup(screen)

    def draw_popup(self, screen):
        w, h = screen.get_size()

        dim = pygame.Surface((w, h), pygame.SRCALPHA)
        dim.fill((0, 0, 0, 150))
        screen.blit(dim, (0, 0))

        box = pygame.Rect(0, 0, 480, 280)
        box.center = (w // 2, h // 2)
        pygame.draw.rect(screen, cell_bg, box, border_radius=18)
        pygame.draw.rect(screen, solved_c, box, 4, border_radius=18)

        title = self.big_font.render("Puzzle Solved!", True, solved_c)
        subtext = self.sub_font.render("Press F2 for a new puzzle or Esc to exit", True, solved_c)
        screen.blit(title, title.get_rect(center=(box.centerx, box.y + 120)))
        screen.blit(subtext, subtext.get_rect(center=(box.centerx, box.bottom - 45)))