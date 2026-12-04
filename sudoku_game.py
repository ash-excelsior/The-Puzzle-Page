import random
import pygame

difficulties = {"Easy": 40, "Medium": 34, "Hard": 28}
default_dif = "Medium"

cell_size = 40
corn_x, corn_y = 325, 225
BG = (30, 33, 43)
text_c = (245, 245, 250)
muted_c = (114, 118, 133)
accent_c = (130, 107, 156)
solved_c = (80, 190, 130)
cell_bg = (245, 245, 250)
cell_line = (222, 232, 250)
cell_same = (190, 228, 200)
cell_selected = (255, 224, 120)
cell_wrong = (255, 160, 160)
cell_solved = (170, 225, 190)
grid_line_c = (50, 55, 75)
number_c = (30, 33, 43)
typednumber_c = (40, 90, 200)
numpad_c = (130, 107, 156)
numpaddone_c = (70, 75, 95)

ARROWS = {
    pygame.K_LEFT: (0, -1),
    pygame.K_RIGHT: (0, 1),
    pygame.K_UP: (-1, 0),
    pygame.K_DOWN: (1, 0),
}

def generate_solution():
    def shuffled(seq):
        return random.sample(list(seq), len(seq))

    groups = range(3)
    rows = [g * 3 + r for g in shuffled(groups) for r in shuffled(groups)]
    cols = [g * 3 + c for g in shuffled(groups) for c in shuffled(groups)]
    nums = shuffled(range(1, 10))
    return [nums[(3 * (r % 3) + r // 3 + c) % 9] for r in rows for c in cols]

def count_solutions(cells, limit=2):
    rows, cols, boxes = [0] * 9, [0] * 9, [0] * 9
    empty = []
    for i, v in enumerate(cells):
        r, c = divmod(i, 9)
        if v:
            bit = 1 << v
            rows[r] |= bit
            cols[c] |= bit
            boxes[r // 3 * 3 + c // 3] |= bit
        else:
            empty.append(i)

    count = 0

    def solve(empty):
        nonlocal count
        if not empty:
            count += 1
            return
        best, best_avail, best_n = None, 0, 10
        for i in empty:
            r, c = divmod(i, 9)
            avail = ~(rows[r] | cols[c] | boxes[r // 3 * 3 + c // 3]) & 0x3FE
            n = bin(avail).count("1")
            if n < best_n:
                best, best_avail, best_n = i, avail, n
                if n <= 1:
                    break
        if best_n == 0:
            return
        r, c = divmod(best, 9)
        b = r // 3 * 3 + c // 3
        rest = [i for i in empty if i != best]
        for v in range(1, 10):
            bit = 1 << v
            if best_avail & bit:
                rows[r] |= bit
                cols[c] |= bit
                boxes[b] |= bit
                solve(rest)
                rows[r] &= ~bit
                cols[c] &= ~bit
                boxes[b] &= ~bit
                if count >= limit:
                    return

    solve(empty)
    return count

def make_puzzle(target_givens):
    solution = generate_solution()
    puzzle = solution[:]
    order = list(range(81))
    random.shuffle(order)
    givens = 81
    for i in order:
        if givens <= target_givens:
            break
        saved = puzzle[i]
        puzzle[i] = 0
        if count_solutions(puzzle) == 1:
            givens -= 1
        else:
            puzzle[i] = saved
    return puzzle, solution

class Sudoku:
    def __init__(self, title="Sudoku"):
        self.big_font = pygame.font.Font("Berylium Bd.otf", 40)
        self.cell_font = pygame.font.Font("Berylium Rg.otf", 33)
        self.given_font = pygame.font.Font("Berylium Rg.otf", 33)
        self.pad_font = pygame.font.Font("Berylium Bd.otf", 35)
        self.head_font = pygame.font.Font("Berylium Bd.otf", 30)
        self.sub_font = pygame.font.Font("Berylium Rg.otf", 25)
        self.label_font = pygame.font.Font("Berylium Bd.otf", 20)
        self.small = pygame.font.Font("Berylium Rg.otf", 18)
        self.help_font = pygame.font.Font("Berylium Rg.otf", 18)

        self.level = default_dif
        self.buttons = []
        self.popup_buttons = []
        self.new_puzzle()

    def new_puzzle(self):
        self.puzzle, self.solution = make_puzzle(difficulties[self.level])
        self.values = self.puzzle[:]
        self.given = [v != 0 for v in self.puzzle]
        self.sel = self.puzzle.index(0)
        self.show_wrong = False
        self.solved = False
        self.show_popup = False
        self.elapsed = 0.0

    def set_digit(self, d):
        if self.solved or self.given[self.sel]:
            return
        self.values[self.sel] = d
        self.show_wrong = False
        self.check_solved()

    def check_solved(self):
        was_solved = self.solved
        self.solved = self.values == self.solution
        if self.solved and not was_solved:
            self.show_popup = True

    def hint(self):
        if self.solved or self.given[self.sel]:
            return
        self.values[self.sel] = self.solution[self.sel]
        self.show_wrong = False
        self.check_solved()

    def save_state(self):
        if self.solved:
            return None
        return {"level": self.level, "puzzle": self.puzzle, "solution": self.solution,
                "values": self.values, "sel": self.sel, "elapsed": self.elapsed}

    def load_state(self, data):
        self.level = data["level"]
        if self.level not in difficulties:
            raise ValueError("unknown level")
        self.puzzle = data["puzzle"]
        self.solution = data["solution"]
        self.values = data["values"]
        if not (len(self.puzzle) == len(self.solution) == len(self.values) == 81):
            raise ValueError("save doesn't match the board size")
        self.given = [v != 0 for v in self.puzzle]
        self.sel = data["sel"]
        if not 0 <= self.sel < 81:
            raise ValueError("saved square is off the board")
        self.elapsed = data["elapsed"]
        self.show_wrong = False
        self.solved = False
        self.show_popup = False

    def next_level(self):
        names = list(difficulties)
        self.level = names[(names.index(self.level) + 1) % len(names)]
        self.new_puzzle()

    def do_action(self, action):
        if action.isdigit():
            self.set_digit(int(action))
        elif action == "hint":
            self.hint()
        elif action == "check":
            self.show_wrong = True
        elif action == "new":
            self.new_puzzle()
        elif action == "level":
            self.next_level()

    def cell_at(self, pos):
        c = (pos[0] - corn_x) // cell_size
        r = (pos[1] - corn_y) // cell_size
        return r * 9 + c if 0 <= r < 9 and 0 <= c < 9 else None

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
            for rect, action in self.buttons:
                if rect.collidepoint(event.pos):
                    self.do_action(action)
                    return
            i = self.cell_at(event.pos)
            if i is not None:
                self.sel = i

        elif event.type == pygame.KEYDOWN:
            key = event.key
            if key in ARROWS:
                dr, dc = ARROWS[key]
                r, c = divmod(self.sel, 9)
                r = min(8, max(0, r + dr))
                c = min(8, max(0, c + dc))
                self.sel = r * 9 + c
            elif key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.do_action("check")
            elif key == pygame.K_F1:
                self.do_action("hint")
            elif key == pygame.K_F2:
                self.do_action("new")
            elif key == pygame.K_F3:
                self.do_action("level")
            elif key in (pygame.K_BACKSPACE, pygame.K_DELETE):
                self.do_action("0")
            elif len(event.unicode) == 1 and event.unicode in "0123456789":
                self.do_action(event.unicode)

    def update(self, dt):
        if not self.solved:
            self.elapsed += dt

    def draw_button(self, screen, rect, text, action, color=numpad_c):
        pygame.draw.rect(screen, color, rect, border_radius=10)
        label = self.label_font.render(text, True, text_c)
        screen.blit(label, label.get_rect(center=rect.center))
        self.buttons.append((rect, action))

    def draw(self, screen):
        w, h = screen.get_size()
        sel_row, sel_col = divmod(self.sel, 9)
        sel_value = self.values[self.sel]

        for i in range(81):
            r, c = divmod(i, 9)
            rect = pygame.Rect(corn_x + c * cell_size, corn_y + r * cell_size, cell_size, cell_size)
            v = self.values[i]
            in_box = (r // 3 == sel_row // 3) and (c // 3 == sel_col // 3)
            if self.solved:
                color = cell_solved
            elif i == self.sel:
                color = cell_selected
            elif self.show_wrong and v and not self.given[i] and v != self.solution[i]:
                color = cell_wrong
            elif sel_value and v == sel_value:
                color = cell_same
            elif r == sel_row or c == sel_col or in_box:
                color = cell_line
            else:
                color = cell_bg
            pygame.draw.rect(screen, color, rect)
            if v:
                font = self.given_font if self.given[i] else self.cell_font
                ink = number_c if self.given[i] else typednumber_c
                text = font.render(str(v), True, ink)
                screen.blit(text, text.get_rect(center=(rect.centerx, rect.centery)))

        size = 9 * cell_size
        for k in range(10):
            width = 3 if k % 3 == 0 else 1
            pygame.draw.line(screen, grid_line_c, (corn_x, corn_y + k * cell_size), (corn_x + size, corn_y + k * cell_size), width)
            pygame.draw.line(screen, grid_line_c, (corn_x + k * cell_size, corn_y), (corn_x + k * cell_size, corn_y + size), width)

        self.buttons = []
        px = corn_x + size + 40
        y = corn_y
        screen.blit(self.head_font.render("NUMBERS", True, accent_c), (px, y))
        y += 34
        bw, bh, gap = 70, 56, 10
        for k in range(9):
            d = k + 1
            rect = pygame.Rect(px + (k % 3) * (bw + gap), y + (k // 3) * (bh + gap), bw, bh)
            left = max(0, 9 - self.values.count(d))
            pygame.draw.rect(screen, numpad_c if left else numpaddone_c, rect, border_radius=10)
            digit = self.pad_font.render(str(d), True, text_c)
            screen.blit(digit, digit.get_rect(center=(rect.centerx, rect.y + 18)))
            note = self.small.render(f"{left} left" if left else "done", True, (215, 225, 245))
            screen.blit(note, note.get_rect(center=(rect.centerx, rect.y + 44)))
            self.buttons.append((rect, str(d)))
        y += 3 * (bh + gap) + 6

        half = (3 * bw + 2 * gap - gap) // 2
        row_h = 42
        self.draw_button(screen, pygame.Rect(px, y, half, row_h), "Erase", "0")
        self.draw_button(screen, pygame.Rect(px + half + gap, y, half, row_h), "Hint", "hint")
        y += row_h + 8
        self.draw_button(screen, pygame.Rect(px, y, half, row_h), "Check", "check")
        self.draw_button(screen, pygame.Rect(px + half + gap, y, half, row_h), "New puzzle", "new")
        y += row_h + 8
        self.draw_button(screen, pygame.Rect(px, y, 3 * bw + 2 * gap, row_h),
                         f"Level: {self.level}", "level", color=(76, 61, 92))

        line1 = "Type 1-9 to fill  |  0 / Backspace: erase  |  Arrows: move"
        line2 = "Enter: check  |  F1: hint  |  F2: new  |  F3: level  |  Esc: back"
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

        title = self.big_font.render(f"{self.level} Puzzle Solved!", True, solved_c)
        subtext = self.sub_font.render("Press F2 for a new puzzle or Esc to exit", True, solved_c)
        screen.blit(title, title.get_rect(center=(box.centerx, box.y + 120)))
        screen.blit(subtext, subtext.get_rect(center=(box.centerx, box.bottom - 45)))