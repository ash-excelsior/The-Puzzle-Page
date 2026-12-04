import json
import os
import sys
import pygame
from crossword_game import Crossword
from sudoku_game import Sudoku
from wordsearch_game import WordSearch
from cryptogram_game import Cryptogram
from picross_game import Picross

width, height = 1280, 720
fps = 60
card_width, img_height = 200, 200
button_height = 48
button_gap = 14
button_c = (130, 107, 156)
button_h = (171, 141, 204)
text_c = (245, 245, 250)
muted = (150, 155, 175)
quit_c = (204, 81, 81)
quit_h = (163, 88, 88)
menu_bg = "menubackground.png"

cards_list = [
    ("Crossword", "crossword.png"),
    ("Sudoku", "sudoku.png"),
    ("Word Search", "wordsearch.png"),
    ("Cryptogram", "crypt.png"),
    ("Picross", "picross.png")
]

def load_image(path, title, size):
    try:
        img = pygame.image.load(path).convert_alpha()
        return pygame.transform.smoothscale(img, size)
    except (FileNotFoundError, pygame.error, TypeError):
        surf = pygame.Surface(size)
        pygame.draw.circle(surf, (255, 255, 255), (size[0] // 2, size[1] // 2), 40, 5)
        font = pygame.font.Font("Berylium Rg.otf", 30)
        label = font.render(title, True, (255, 255, 255))
        surf.blit(label, label.get_rect(center=(size[0] // 2, size[1] // 2)))
        return surf

def make_background(size, path=menu_bg):
    w, h = size
    try:
        img = pygame.image.load(path).convert()
        scale = max(w / img.get_width(), h / img.get_height())
        img = pygame.transform.smoothscale(
            img, (int(img.get_width() * scale) + 1, int(img.get_height() * scale) + 1))
        surf = pygame.Surface(size)
        surf.blit(img, img.get_rect(center=(w // 2, h // 2)))
        return surf
    except (FileNotFoundError, pygame.error):
        surf = pygame.Surface(size)
        return surf

class Button:
    def __init__(self, text, rect, color=button_c, hover_color=button_h):
        self.text = text
        self.rect = rect
        self.color = color
        self.hover_color = hover_color
    def draw(self, screen, font, highlighted):
        color = self.hover_color if highlighted else self.color
        pygame.draw.rect(screen, color, self.rect, border_radius=12)
        label = font.render(self.text, True, text_c)
        screen.blit(label, label.get_rect(center=self.rect.center))

class Card:
    def __init__(self, title, image_path, center_x, top):
        self.title = title
        self.image = load_image(image_path, title, (card_width, img_height))
        self.image_rect = self.image.get_rect(midtop=(center_x, top))
        button_rect = pygame.Rect(0, 0, card_width, button_height)
        button_rect.midtop = (center_x, self.image_rect.bottom + button_gap)
        self.button = Button(f"{title}", button_rect)
    def draw(self, screen, font, highlighted):
        screen.blit(self.image, self.image_rect)
        if highlighted:
            pygame.draw.rect(screen, text_c, self.image_rect.inflate(8, 8), 3, border_radius=6)
        self.button.draw(screen, font, highlighted)

def build_cards():
    n = len(cards_list)
    gap = (width - n * card_width) / (n + 1)
    top = 250
    cards = []
    for i, (title, path) in enumerate(cards_list):
        center_x = int(gap + card_width / 2 + i * (card_width + gap))
        cards.append(Card(title, path, center_x, top))
    return cards

save_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "savegame.json")

class SaveManager:
    def __init__(self, path):
        self.path = path
        self.saves = self.read()

    def read(self):
        try:
            with open(self.path) as f:
                data = json.load(f)
            return data if isinstance(data, dict) else {}
        except (OSError, ValueError):
            return {}

    def write(self):
        try:
            tmp = self.path + ".tmp"
            with open(tmp, "w") as f:
                json.dump(self.saves, f)
            os.replace(tmp, self.path)
        except (OSError, TypeError, ValueError):
            pass

    def open_game(self, game_class, title):
        game = game_class(title)
        if title in self.saves and hasattr(game, "load_state"):
            try:
                game.load_state(self.saves[title])
            except Exception:
                game = game_class(title)
        return game

    def save_game(self, game, title):
        if not hasattr(game, "save_state"):
            return
        data = game.save_state()
        if data is None:
            self.saves.pop(title, None)
        else:
            self.saves[title] = data
        self.write()

def quit_game():
    pygame.quit()
    sys.exit()

games = {
    "Crossword": Crossword,
    "Sudoku": Sudoku,
    "Word Search": WordSearch,
    "Cryptogram": Cryptogram,
    "Picross": Picross
}

def main():
    pygame.init()
    pygame.display.set_caption("The Puzzle Page")
    screen = pygame.display.set_mode((width, height))
    clock = pygame.time.Clock()
    bg = make_background((width, height))
    button_font = pygame.font.Font("Berylium Bd.otf", 35)

    cards = build_cards()
    quit_rect = pygame.Rect(1150, 650, 100, 50)
    quit_button = Button("Quit", quit_rect, quit_c, quit_h)

    buttons = [c.button for c in cards] + [quit_button]
    saver = SaveManager(save_path)
    selected = 0
    state = "menu"
    game = None
    game_title = None
    autosave = 0
    dt = 0

    def activate(index):
        nonlocal state, game, game_title, autosave
        if index == len(cards):
            quit_game()
        title = cards[index].title
        game_class = games.get(title)
        game = saver.open_game(game_class, title)
        game_title = title
        autosave = 0
        state = "playing"

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                if state == "playing":
                    saver.save_game(game, game_title)
                quit_game()

            if state == "menu":
                if event.type == pygame.MOUSEMOTION:
                    for i, b in enumerate(buttons):
                        if b.rect.collidepoint(event.pos):
                            selected = i
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    for i, b in enumerate(buttons):
                        if b.rect.collidepoint(event.pos):
                            selected = i
                            activate(i)
                elif event.type == pygame.KEYDOWN:
                    quit_index = len(cards)
                    if event.key == pygame.K_RIGHT:
                        selected = (selected + 1) % len(buttons)
                    elif event.key == pygame.K_LEFT:
                        selected = (selected - 1) % len(buttons)
                    elif event.key == pygame.K_DOWN:
                        if selected == quit_index:
                            selected = 0
                    elif event.key == pygame.K_UP:
                        if selected == quit_index:
                            selected = len(cards) - 1
                    elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        activate(selected)

            elif state == "playing":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    saver.save_game(game, game_title)
                    state = "menu"
                else:
                    game.handle_event(event)

        screen.blit(bg, (0, 0))
        if state == "menu":
            for i, card in enumerate(cards):
                card.draw(screen, button_font, highlighted=(i == selected))
            quit_button.draw(screen, button_font, highlighted=(selected == len(cards)))
        else:
            game.update(dt)
            autosave += dt
            if autosave >= 30:
                saver.save_game(game, game_title)
                autosave = 0
            game.draw(screen)

        pygame.display.flip()
        dt = clock.tick(fps) / 1000

if __name__ == "__main__":
    main()