import random
import string
import pygame

themes = {
    "Space": [
        "PLANET", "GALAXY", "COMET", "ORBIT", "ROCKET", "NEBULA", "METEOR", "SATURN",
        "JUPITER", "MERCURY", "NEPTUNE", "ECLIPSE", "GRAVITY", "COSMOS", "PULSAR",
        "QUASAR", "ASTEROID", "SUPERNOVA", "SATELLITE", "TELESCOPE", "ASTRONAUT",
        "UNIVERSE", "CAPSULE", "LAUNCH", "STATION", "VOYAGER", "APOLLO", "ZENITH",
    ],
    "Animals": [
        "TIGER", "ZEBRA", "ELEPHANT", "GIRAFFE", "DOLPHIN", "PENGUIN", "KANGAROO",
        "CHEETAH", "GORILLA", "LEOPARD", "BUFFALO", "HEDGEHOG", "SQUIRREL", "OCTOPUS",
        "PANTHER", "FLAMINGO", "CROCODILE", "CHAMELEON", "RHINOCEROS", "HIPPO",
        "PARROT", "TURTLE", "RABBIT", "OSTRICH", "BEAVER", "OTTER", "MONKEY", "FALCON",
    ],
    "Food": [
        "PIZZA", "PASTA", "BURGER", "SANDWICH", "PANCAKE", "WAFFLE", "COOKIE", "BROWNIE",
        "NOODLES", "DUMPLING", "BURRITO", "SPAGHETTI", "CHEESE", "BUTTER", "PRETZEL",
        "MUFFIN", "CUPCAKE", "POPCORN", "SALAD", "SUSHI", "OMELETTE", "LASAGNA",
        "MUSHROOM", "AVOCADO", "PINEAPPLE", "STRAWBERRY", "BLUEBERRY", "CHOCOLATE",
    ],
    "Coding": [
        "PYTHON", "SCRIPT", "FUNCTION", "VARIABLE", "STRING", "INTEGER", "BOOLEAN",
        "COMPILER", "DEBUG", "LOOP", "CLASS", "OBJECT", "MODULE", "SYNTAX", "ARRAY",
        "SERVER", "BROWSER", "NETWORK", "DATABASE", "ALGORITHM", "KEYBOARD", "PROGRAM",
        "PIXEL", "SPRITE", "RANDOM", "IMPORT", "RETURN", "LIBRARY", "TERMINAL",
    ],
    "Sports": [
        "SOCCER", "TENNIS", "HOCKEY", "BASEBALL", "BASKETBALL", "FOOTBALL", "VOLLEYBALL",
        "CRICKET", "RUGBY", "SWIMMING", "CYCLING", "RUNNING", "BOXING", "WRESTLING",
        "SKIING", "SURFING", "ARCHERY", "FENCING", "CLIMBING", "ROWING", "SKATING",
        "GYMNASTICS", "MARATHON", "TROPHY", "MEDAL", "STADIUM", "COACH", "CHAMPION",
    ],
    "Fantasy": [
        "DRAGON", "WIZARD", "GOBLIN", "KNIGHT", "CASTLE", "SWORD", "SHIELD", "POTION",
        "QUEST", "DUNGEON", "PALADIN", "ROGUE", "DWARF", "TROLL", "GRIFFIN", "PHOENIX",
        "UNICORN", "WARLOCK", "SORCERER", "TAVERN", "TREASURE", "AMULET", "SCEPTER",
        "KINGDOM", "WYVERN", "GOLEM", "MINOTAUR", "CENTAUR", "SPELL",
    ],
}
all_words = sorted({w for words in themes.values() for w in words})

grid_size = 12
words_per_puzzle = 10
difficulties = {
    "Easy": [(0, 1), (1, 0)],
    "Medium": [(0, 1), (1, 0), (1, 1), (-1, 1)],
    "Hard": [(0, 1), (1, 0), (1, 1), (-1, 1), (0, -1), (-1, 0), (-1, -1), (1, -1)],
}

def pick_words(pool, count):
    pool = [w for w in pool if len(w) <= grid_size]
    random.shuffle(pool)
    chosen = []
    for w in pool:
        if any(w in c or w[::-1] in c or c in w or c[::-1] in w for c in chosen):
            continue
        chosen.append(w)
        if len(chosen) == count:
            break
    return chosen

def build_puzzle(pool, directions):
    best = None
    for _ in range(20):
        grid = [[""] * grid_size for _ in range(grid_size)]
        placements = {}
        for word in sorted(pick_words(pool, words_per_puzzle), key=len, reverse=True):
            for _ in range(300):
                dr, dc = random.choice(directions)
                r, c = random.randrange(grid_size), random.randrange(grid_size)
                cells = [(r + dr * i, c + dc * i) for i in range(len(word))]
                er, ec = cells[-1]
                if not (0 <= er < grid_size and 0 <= ec < grid_size):
                    continue
                if all(grid[rr][cc] in ("", word[i]) for i, (rr, cc) in enumerate(cells)):
                    for i, (rr, cc) in enumerate(cells):
                        grid[rr][cc] = word[i]
                    placements[word] = cells
                    break
        if best is None or len(placements) > len(best[1]):
            best = (grid, placements)
        if len(placements) >= words_per_puzzle:
            break
    grid, placements = best
    for r in range(grid_size):
        for c in range(grid_size):
            if grid[r][c] == "":
                grid[r][c] = random.choice(string.ascii_uppercase)
    return grid, placements

def line_cells(a, b):
    dr, dc = b[0] - a[0], b[1] - a[1]
    n = max(abs(dr), abs(dc))
    if n == 0:
        return [a]
    if dr != 0 and dc != 0 and abs(dr) != abs(dc):
        return None
    sr, sc = (dr > 0) - (dr < 0), (dc > 0) - (dc < 0)
    return [(a[0] + i * sr, a[1] + i * sc) for i in range(n + 1)]

panel_w = 1200
cell_size = 35
corn_y = 220
gap = 50
list_w = 260
BG = (30, 33, 43)
text_c = (0, 0, 0)
muted_c = (114, 118, 133)
accent_c = (130, 107, 156)
solved_c = (80, 190, 130)
cell_bg = (245, 245, 250)
cell_active = (190, 215, 255)
cell_selected = (255, 224, 120)
cell_wrong = (255, 160, 160)
border_c = (60, 65, 85)
ink_c = (30, 33, 43)
found_colors = [
    (190, 230, 200), (200, 215, 250), (250, 215, 190), (235, 200, 245),
    (250, 240, 170), (190, 235, 235), (250, 200, 205), (215, 235, 185),
    (205, 205, 250), (245, 220, 200), (200, 240, 215), (255, 215, 235),
]

class WordSearch:
    def __init__(self, title="Word Search"):
        self.big_font = pygame.font.Font("Berylium Bd.otf", 40)
        self.letter_font = pygame.font.Font("Berylium Rg.otf", 30)
        self.head_font = pygame.font.Font("Berylium Bd.otf", 30)
        self.word_font = pygame.font.Font("Berylium Rg.otf", 25)
        self.sub_font = pygame.font.Font("Berylium Rg.otf", 25)
        self.small = pygame.font.Font("Berylium Rg.otf", 20)
        self.help_font = pygame.font.Font("Berylium Rg.otf", 18)

        self.theme = "Mixed"
        self.difficulty = "Medium"
        self.popup_buttons = []
        self.update_layout(panel_w)
        self.new_puzzle()

    def update_layout(self, w):
        grid_w = grid_size * cell_size
        self.gx = (w - (grid_w + gap + list_w)) // 2
        self.list_x = self.gx + grid_w + gap

    def new_puzzle(self):
        pool = all_words if self.theme == "Mixed" else themes[self.theme]
        self.grid, self.placements = build_puzzle(pool, difficulties[self.difficulty])
        self.words = sorted(self.placements)
        self.found = {}
        self.hint_cells = set()
        self.anchor = None
        self.drag_end = None
        self.dragging = False
        self.flash_cells = []
        self.flash_time = 0.0
        self.solved = False
        self.show_popup = False
        self.elapsed = 0.0

    def save_state(self):
        if self.solved:
            return None
        return {"theme": self.theme, "difficulty": self.difficulty, "grid": self.grid,
                "placements": {w: [list(c) for c in cells] for w, cells in self.placements.items()},
                "found": {w: [[list(c) for c in cells], list(color)]
                          for w, (cells, color) in self.found.items()},
                "hints": [list(c) for c in self.hint_cells], "elapsed": self.elapsed}

    def load_state(self, data):
        self.theme = data["theme"]
        self.difficulty = data["difficulty"]
        self.grid = data["grid"]
        self.placements = {w: [tuple(c) for c in cells] for w, cells in data["placements"].items()}
        self.words = sorted(self.placements)
        self.found = {w: ([tuple(c) for c in cells], tuple(color))
                      for w, (cells, color) in data["found"].items()}
        self.hint_cells = {tuple(c) for c in data["hints"]}
        self.elapsed = data["elapsed"]
        if len(self.grid) != grid_size or any(len(row) != grid_size for row in self.grid):
            raise ValueError("save doesn't match the grid size")
        self.anchor = None
        self.drag_end = None
        self.dragging = False
        self.flash_cells = []
        self.flash_time = 0.0
        self.solved = False
        self.show_popup = False

    def next_theme(self):
        choices = ["Mixed"] + list(themes)
        self.theme = choices[(choices.index(self.theme) + 1) % len(choices)]
        self.new_puzzle()

    def next_difficulty(self):
        names = list(difficulties)
        self.difficulty = names[(names.index(self.difficulty) + 1) % len(names)]
        self.new_puzzle()

    def cell_at(self, pos):
        c = (pos[0] - self.gx) // cell_size
        r = (pos[1] - corn_y) // cell_size
        return (r, c) if 0 <= r < grid_size and 0 <= c < grid_size else None

    def selection_cells(self):
        if self.anchor is None:
            return []
        cells = line_cells(self.anchor, self.drag_end or self.anchor)
        return cells if cells else [self.anchor]

    def try_select(self, a, b):
        cells = line_cells(a, b)
        if not cells or len(cells) < 2:
            return
        text = "".join(self.grid[r][c] for r, c in cells)
        for word in self.words:
            if word not in self.found and (text == word or text[::-1] == word):
                color = found_colors[len(self.found) % len(found_colors)]
                self.found[word] = (cells, color)
                self.check_solved()
                return
        self.flash_cells = cells
        self.flash_time = 0.4

    def check_solved(self):
        was_solved = self.solved
        self.solved = len(self.found) == len(self.words)
        if self.solved and not was_solved:
            self.show_popup = True

    def hint(self):
        left = [w for w in self.words if w not in self.found]
        if left:
            self.hint_cells.add(self.placements[random.choice(left)][0])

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

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_F2:
                self.new_puzzle()
            elif event.key == pygame.K_F3:
                self.next_theme()
            elif event.key == pygame.K_F4:
                self.next_difficulty()
            elif event.key == pygame.K_F1 and not self.solved:
                self.hint()
            return

        if self.solved:
            return

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            cell = self.cell_at(event.pos)
            if cell is None:
                self.anchor = self.drag_end = None
                return
            if self.anchor is not None and cell != self.anchor and line_cells(self.anchor, cell):
                self.try_select(self.anchor, cell)
                self.anchor = self.drag_end = None
                return
            self.anchor = self.drag_end = cell
            self.dragging = True

        elif event.type == pygame.MOUSEMOTION and self.dragging:
            cell = self.cell_at(event.pos)
            if cell is not None:
                self.drag_end = cell

        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1 and self.dragging:
            self.dragging = False
            if self.drag_end != self.anchor:
                self.try_select(self.anchor, self.drag_end)
                self.anchor = self.drag_end = None

    def update(self, dt):
        if not self.solved:
            self.elapsed += dt
        if self.flash_time > 0:
            self.flash_time -= dt
            if self.flash_time <= 0:
                self.flash_cells = []

    def draw(self, screen):
        w, h = screen.get_size()
        self.update_layout(w)
        preview = set(self.selection_cells())
        flash = set(self.flash_cells)
        found_color = {}
        for cells, color in self.found.values():
            for cell in cells:
                found_color[cell] = color

        for r in range(grid_size):
            for c in range(grid_size):
                rect = pygame.Rect(self.gx + c * cell_size, corn_y + r * cell_size, cell_size, cell_size)
                if (r, c) in flash:
                    color = cell_wrong
                elif (r, c) in preview:
                    color = cell_active
                elif (r, c) in found_color:
                    color = found_color[(r, c)]
                elif (r, c) in self.hint_cells:
                    color = cell_selected
                else:
                    color = cell_bg
                pygame.draw.rect(screen, color, rect)
                pygame.draw.rect(screen, border_c, rect, 1)
                letter = self.letter_font.render(self.grid[r][c], True, ink_c)
                screen.blit(letter, letter.get_rect(center=(rect.centerx, rect.centery)))

        px = self.list_x
        y = corn_y
        screen.blit(self.head_font.render("WORDS", True, accent_c), (px, y))
        y += 34
        screen.blit(self.small.render(f"{self.theme}  |  {self.difficulty}", True, muted_c), (px, y))
        y += 24
        status = self.small.render(
                f"Found {len(self.found)}/{len(self.words)}", True, muted_c)
        screen.blit(status, (px, y))
        y += 34
        for word in self.words:
            swatch = pygame.Rect(px, y + 3, 18, 18)
            if word in self.found:
                pygame.draw.rect(screen, self.found[word][1], swatch, border_radius=4)
                text = self.word_font.render(word, True, muted_c)
                screen.blit(text, (px + 28, y))
                mid = y + text.get_height() // 2
                pygame.draw.line(screen, muted_c, (px + 28, mid), (px + 28 + text.get_width(), mid), 2)
            else:
                pygame.draw.rect(screen, cell_bg, swatch, border_radius=4)
                screen.blit(self.word_font.render(word, True, text_c), (px + 28, y))
            pygame.draw.rect(screen, border_c, swatch, 1, border_radius=4)
            y += 30

        line1 = "Drag across a word or click its first and last letter"
        line2 = "F1: hint  |  F2: new puzzle  |  F3: theme  |  F4: difficulty  |  Esc: back"
        screen.blit(self.help_font.render(line1, True, muted_c), (25, h - 62))
        screen.blit(self.help_font.render(line2, True, muted_c), (25, h - 36))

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

        title = self.big_font.render(f"{self.difficulty} Puzzle Solved!", True, solved_c)
        subtext = self.sub_font.render("Press F2 for a new puzzle or Esc to exit", True, solved_c)
        screen.blit(title, title.get_rect(center=(box.centerx, box.y + 120)))
        screen.blit(subtext, subtext.get_rect(center=(box.centerx, box.bottom - 45)))