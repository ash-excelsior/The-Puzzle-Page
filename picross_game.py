import random
import pygame

difficulties = {"Easy": 5, "Medium": 10, "Hard": 15}

def runs(line):
    out, cur = [], 0
    for v in line:
        if v == 1:
            cur += 1
        elif cur:
            out.append(cur)
            cur = 0
    if cur:
        out.append(cur)
    return out

def solve_line(clue, line):
    n, k = len(line), len(clue)
    ok = [[False] * (k + 1) for _ in range(n + 2)]
    ok[n][k] = ok[n + 1][k] = True

    def fits(i, L):
        return i + L <= n and all(line[x] != 0 for x in range(i, i + L)) and (i + L == n or line[i + L] != 1)

    for i in range(n - 1, -1, -1):
        for j in range(k, -1, -1):
            res = line[i] != 1 and ok[i + 1][j]
            if not res and j < k and fits(i, clue[j]):
                res = ok[min(i + clue[j] + 1, n)][j + 1]
            ok[i][j] = res
    if not ok[0][0]:
        return None
    can_fill, can_empty = [False] * n, [False] * n
    reach = [[False] * (k + 1) for _ in range(n + 2)]
    reach[0][0] = True
    for i in range(n):
        for j in range(k + 1):
            if not (reach[i][j] and ok[i][j]):
                continue
            if line[i] != 1 and ok[i + 1][j]:
                can_empty[i] = True
                reach[i + 1][j] = True
            if j < k and fits(i, clue[j]):
                nxt = min(i + clue[j] + 1, n)
                if ok[nxt][j + 1]:
                    for x in range(i, i + clue[j]):
                        can_fill[x] = True
                    if i + clue[j] < n:
                        can_empty[i + clue[j]] = True
                    reach[nxt][j + 1] = True
    out = []
    for i in range(n):
        if can_fill[i] and not can_empty[i]:
            out.append(1)
        elif can_empty[i] and not can_fill[i]:
            out.append(0)
        else:
            out.append(line[i])
    return out

def line_solvable(row_clues, col_clues):
    n = len(row_clues)
    g = [[None] * n for _ in range(n)]
    changed = True
    while changed:
        changed = False
        for r in range(n):
            new = solve_line(row_clues[r], g[r])
            if new is None:
                return False
            if new != g[r]:
                g[r] = new
                changed = True
        for c in range(n):
            col = [g[r][c] for r in range(n)]
            new = solve_line(col_clues[c], col)
            if new is None:
                return False
            if new != col:
                for r in range(n):
                    g[r][c] = new[r]
                changed = True
    return all(v is not None for row in g for v in row)

def random_grid(n, density=0.6):
    g = [[1 if random.random() < density else 0 for _ in range(n)] for _ in range(n)]
    new = [row[:] for row in g]
    for r in range(n):
        for c in range(n):
            near = [g[rr][cc] for rr in range(max(0, r - 1), min(n, r + 2))
                    for cc in range(max(0, c - 1), min(n, c + 2))]
            if sum(near) * 2 > len(near):
                new[r][c] = 1
            elif sum(near) * 2 < len(near):
                new[r][c] = 0
    return new

def clues_of(g):
    n = len(g)
    return [runs(row) for row in g], [runs([g[r][c] for r in range(n)]) for c in range(n)]

def make_puzzle(n):
    fallback = None
    for _ in range(200):
        grid = random_grid(n)
        row_clues, col_clues = clues_of(grid)
        if any(not c for c in row_clues) or any(not c for c in col_clues):
            continue
        if fallback is None:
            fallback = (grid, row_clues, col_clues)
        if line_solvable(row_clues, col_clues):
            return grid, row_clues, col_clues
    if fallback is None:
        grid = random_grid(n)
        for r in range(n):
            if not any(grid[r]):
                grid[r][random.randrange(n)] = 1
        for c in range(n):
            if not any(grid[r][c] for r in range(n)):
                grid[random.randrange(n)][c] = 1
        fallback = (grid,) + clues_of(grid)
    return fallback

panel_w = 1200
panel_h = 946
max_cell = 60
corn_y = 220
side_margin = 130
BG = (30, 33, 43)
text_c = (0, 0, 0)
muted_c = (114, 118, 133)
accent_c = (130, 107, 156)
solved_c = (80, 190, 130)
cell_bg = (245, 245, 250)
cell_active = (205, 220, 250)
cell_wrong = (255, 160, 160)
clue_bg = (236, 227, 240)
border_c = (60, 65, 85)
ink_c = (130, 107, 156)

class Picross:
    def __init__(self, title="Picross"):
        self.big_font = pygame.font.Font("Berylium Rg.otf", 56)
        self.sub_font = pygame.font.Font("Berylium Rg.otf", 25)
        self.help_font = pygame.font.Font("Berylium Rg.otf", 18)

        self.difficulty = "Medium"
        self.mode = "fill"
        self.popup_buttons = []
        self.mouse_pos = (-1, -1)
        self.new_puzzle()

    def new_puzzle(self):
        self.n = difficulties[self.difficulty]
        self.solution, self.row_clues, self.col_clues = make_puzzle(self.n)
        self.state = [[0] * self.n for _ in range(self.n)]
        self.stroke = None
        self.show_wrong = False
        self.solved = False
        self.show_popup = False
        self.elapsed = 0.0
        self.update_layout(panel_w, panel_h)

    def save_state(self):
        if self.solved:
            return None
        return {"difficulty": self.difficulty, "mode": self.mode, "solution": self.solution,
                "row_clues": self.row_clues, "col_clues": self.col_clues,
                "state": self.state, "elapsed": self.elapsed}

    def load_state(self, data):
        self.difficulty = data["difficulty"]
        self.mode = data["mode"]
        self.n = difficulties[self.difficulty]
        self.solution = data["solution"]
        self.row_clues = data["row_clues"]
        self.col_clues = data["col_clues"]
        self.state = data["state"]
        self.elapsed = data["elapsed"]
        if len(self.state) != self.n or any(len(row) != self.n for row in self.state):
            raise ValueError("save doesn't match the puzzle size")
        self.stroke = None
        self.show_wrong = False
        self.solved = False
        self.show_popup = False
        self.update_layout(panel_w, panel_h)

    def next_difficulty(self):
        names = list(difficulties)
        self.difficulty = names[(names.index(self.difficulty) + 1) % len(names)]
        self.new_puzzle()

    def update_layout(self, w, h):
        n = self.n
        most_row = max(1, max(len(c) for c in self.row_clues))
        most_col = max(1, max(len(c) for c in self.col_clues))
        avail_h = (h - 80) - corn_y
        avail_w = w - 2 * side_margin
        cell = int(min(max_cell, (avail_h - 8) / (n + 0.62 * most_col), (avail_w - 8) / (n + 0.7 * most_row)))
        self.cell = max(cell, 16)
        self.num_w = int(self.cell * 0.7)
        self.num_h = int(self.cell * 0.62)
        self.clue_w = most_row * self.num_w + 8
        self.clue_h = most_col * self.num_h + 8
        self.gx = (w - (self.clue_w + n * self.cell)) // 2 + self.clue_w
        self.gy = corn_y + self.clue_h
        self.clue_font = pygame.font.Font("Berylium Rg.otf", max(14, int(self.cell * 0.6)))
        self.layout_size = (w, h)

    def cell_at(self, pos):
        c = (pos[0] - self.gx) // self.cell
        r = (pos[1] - self.gy) // self.cell
        return (r, c) if 0 <= r < self.n and 0 <= c < self.n else None

    def check_solved(self):
        was_solved = self.solved
        self.solved = (all(runs(self.state[r]) == self.row_clues[r] for r in range(self.n)) and
                       all(runs([self.state[r][c] for r in range(self.n)]) == self.col_clues[c]
                           for c in range(self.n)))
        if self.solved and not was_solved:
            self.show_popup = True
            self.stroke = None

    def hint(self):
        wrong = [(r, c) for r in range(self.n) for c in range(self.n)
                 if (self.solution[r][c] == 1 and self.state[r][c] != 1) or
                    (self.solution[r][c] == 0 and self.state[r][c] == 1)]
        if wrong:
            r, c = random.choice(wrong)
            self.state[r][c] = 1 if self.solution[r][c] == 1 else 2
            self.show_wrong = False
            self.check_solved()

    def start_stroke(self, button, cell):
        kind = self.mode if button == 1 else ("mark" if self.mode == "fill" else "fill")
        value = 1 if kind == "fill" else 2
        r, c = cell
        if self.state[r][c] == value:
            self.stroke = {"paint": 0, "target": value}
        else:
            self.stroke = {"paint": value, "target": None}
        self.stroke.update(anchor=cell, last=cell, axis=None)
        self.paint(r, c)

    def paint(self, r, c):
        s = self.stroke
        if s["paint"] == 0:
            if self.state[r][c] == s["target"]:
                self.state[r][c] = 0
        else:
            self.state[r][c] = s["paint"]
        self.show_wrong = False

    def drag_to(self, cell):
        s = self.stroke
        ar, ac = s["anchor"]
        if s["axis"] is None:
            if cell == s["anchor"]:
                return
            s["axis"] = "row" if abs(cell[1] - ac) >= abs(cell[0] - ar) else "col"
        target = (ar, cell[1]) if s["axis"] == "row" else (cell[0], ac)
        lr, lc = s["last"]
        while (lr, lc) != target:
            lr += (target[0] > lr) - (target[0] < lr)
            lc += (target[1] > lc) - (target[1] < lc)
            self.paint(lr, lc)
        s["last"] = target
        self.check_solved()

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
            key = event.key
            if key == pygame.K_F2:
                self.new_puzzle()
            elif key == pygame.K_F3:
                self.next_difficulty()
            elif key in (pygame.K_SPACE, pygame.K_TAB):
                self.mode = "mark" if self.mode == "fill" else "fill"
            elif self.solved:
                return
            elif key == pygame.K_F1:
                self.hint()
            elif key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.show_wrong = True
            return

        if self.solved:
            return

        if event.type == pygame.MOUSEBUTTONDOWN and event.button in (1, 3):
            cell = self.cell_at(event.pos)
            if cell is not None:
                self.start_stroke(event.button, cell)
                self.check_solved()
        elif event.type == pygame.MOUSEMOTION and self.stroke:
            cell = self.cell_at(event.pos)
            if cell is not None:
                self.drag_to(cell)
        elif event.type == pygame.MOUSEBUTTONUP:
            self.stroke = None
            self.check_solved()

    def update(self, dt):
        if not self.solved:
            self.elapsed += dt

    def draw(self, screen):
        w, h = screen.get_size()
        if (w, h) != self.layout_size:
            self.update_layout(w, h)
        n, cell = self.n, self.cell
        hover = self.cell_at(self.mouse_pos)


        left = self.gx - self.clue_w
        pygame.draw.rect(screen, clue_bg, pygame.Rect(self.gx, corn_y, n * cell, self.clue_h))
        pygame.draw.rect(screen, clue_bg, pygame.Rect(left, self.gy, self.clue_w, n * cell))


        for r in range(n):
            done = runs(self.state[r]) == self.row_clues[r]
            x = self.gx - 8
            for num in reversed(self.row_clues[r] or [0]):
                text = self.clue_font.render(str(num), True, muted_c if done else text_c)
                screen.blit(text, text.get_rect(midright=(x, self.gy + r * cell + cell // 2)))
                x -= self.num_w

        for c in range(n):
            done = runs([self.state[r][c] for r in range(n)]) == self.col_clues[c]
            y = self.gy - 6
            for num in reversed(self.col_clues[c] or [0]):
                text = self.clue_font.render(str(num), True, muted_c if done else text_c)
                screen.blit(text, text.get_rect(midbottom=(self.gx + c * cell + cell // 2, y)))
                y -= self.num_h

        for r in range(n):
            for c in range(n):
                rect = pygame.Rect(self.gx + c * cell, self.gy + r * cell, cell, cell)
                s = self.state[r][c]
                if s == 1:
                    color = solved_c if self.solved else ink_c
                    if self.show_wrong and self.solution[r][c] == 0:
                        color = cell_wrong
                elif hover and (hover[0] == r or hover[1] == c) and not self.solved:
                    color = cell_active
                else:
                    color = cell_bg
                pygame.draw.rect(screen, color, rect)
                pygame.draw.rect(screen, border_c, rect, 1)
                if s == 2:
                    m = max(4, cell // 4)
                    pygame.draw.line(screen, muted_c, (rect.x + m, rect.y + m), (rect.right - m, rect.bottom - m), 2)
                    pygame.draw.line(screen, muted_c, (rect.right - m, rect.y + m), (rect.x + m, rect.bottom - m), 2)
        size = n * cell
        for i in range(n + 1):
            if i % 5 == 0 or i == n:
                pygame.draw.line(screen, ink_c, (self.gx, self.gy + i * cell), (self.gx + size, self.gy + i * cell), 3)
                pygame.draw.line(screen, ink_c, (self.gx + i * cell, self.gy), (self.gx + i * cell, self.gy + size), 3)
        if hover and not self.solved:
            r, c = hover
            pygame.draw.rect(screen, accent_c, pygame.Rect(self.gx + c * cell, self.gy + r * cell, cell, cell), 3)


        line1 = "Click or drag to fill  |  Right click or drag to mark X  |  Space: swap fill / mark"
        if self.difficulty == "Hard":
            line2 = f"Enter: check  |  F1: hint  |  F2: new puzzle  |  F3: change difficulty (current: {self.difficulty.lower()} 15x15)  |  Esc: back"
        elif self.difficulty == "Easy":
            line2 = f"Enter: check  |  F1: hint  |  F2: new puzzle  |  F3: change difficulty (current: {self.difficulty.lower()} 5x5)  |  Esc: back"
        else:
            line2 = f"Enter: check  |  F1: hint  |  F2: new puzzle  |  F3: change difficulty (current: {self.difficulty.lower()} 10x10)  |  Esc: back"
        screen.blit(self.help_font.render(line1, True, muted_c), (25, h - 62))
        screen.blit(self.help_font.render(line2, True, muted_c), (25, h - 36))

        if self.show_popup:
            self.draw_popup(screen)

    def draw_popup(self, screen):
        w, h = screen.get_size()

        dim = pygame.Surface((w, h), pygame.SRCALPHA)
        dim.fill((0, 0, 0, 150))
        screen.blit(dim, (0, 0))

        box = pygame.Rect(0, 0, 480, 300)
        box.center = (w // 2, h // 2)
        pygame.draw.rect(screen, cell_bg, box, border_radius=18)
        pygame.draw.rect(screen, solved_c, box, 4, border_radius=18)

        title = self.big_font.render(f"{self.n}x{self.n} Puzzle Solved!", True, solved_c)
        subtext = self.sub_font.render("Press F2 for a new puzzle or Esc to exit", True, solved_c)
        screen.blit(title, title.get_rect(center=(box.centerx, box.y + 120)))
        screen.blit(subtext, subtext.get_rect(center=(box.centerx, box.bottom - 45)))