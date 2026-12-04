import collections
import random
import string
import pygame

quotes = [
    ("To exist or not to exist remains the central question.", "William Shakespeare"),
    ("All happy families resemble one another, while each unhappy one suffers in its own way.", "Leo Tolstoy"),
    ("It was the best of eras and the worst of eras simultaneously.", "Charles Dickens"),
    ("Call me Ishmael, and prepare for a voyage across deep waters.", "Herman Melville"),
    ("A truth universally acknowledged is that a single wealthy man must need a wife.", "Jane Austen"),
    ("Beware of ambition and pride, for they can destroy what you love most.", "Mary Shelley"),
    ("Whoever fights monsters should take care not to become one in the process.", "Friedrich Nietzsche"),
    ("Big Brother is always watching every move and thought.", "George Orwell"),
    ("It is easier to feel empathy when you step into someone else's shoes.", "Harper Lee"),
    ("We are all shaped by the past, even as we try to row against it into the future.", "F. Scott Fitzgerald"),
    ("Sometimes surviving is simply a matter of going on without knowing why.", "Samuel Beckett"),
    ("All animals are equal, though some claim more power than others.", "George Orwell"),
    ("You never truly understand a person until you view things from their perspective.", "Harper Lee"),
    ("Hope is the thing with feathers that perches quietly inside the soul.", "Emily Dickinson"),
    ("Not all those who wander across the map are lost.", "J.R.R. Tolkien"),
    ("Even the smallest person can change the course of history.", "J.R.R. Tolkien"),
    ("A reader lives a thousand lives before dying, whereas a non-reader lives only one.", "George R.R. Martin"),
    ("Power tends to corrupt, and absolute power corrupts completely.", "Lord Acton"),
    ("We accept the love we believe we deserve.", "Stephen Chbosky"),
    ("The only way out of difficulty is often right through the middle of it.", "Robert Frost"),
    ("So we beat onward like boats against the current, carried back endlessly into the past.", "F. Scott Fitzgerald"),
    ("There is no greater agony than bearing an untold story inside you.", "Maya Angelou"),
    ("Everything was beautiful, and nothing hurt in the end.", "Kurt Vonnegut"),
    ("If you want to go fast, travel alone; if you want to go far, travel together.", "African Proverb"),
    ("Courage is acting despite fear, not the absence of fear itself.", "Mark Twain"),
    ("A room of one's own and financial independence are vital for creative freedom.", "Virginia Woolf"),
    ("Time moves differently depending on what holds your attention.", "Albert Einstein"),
    ("Kindness is a language that deaf people can hear and blind people can see.", "Mark Twain"),
    ("We are what we repeatedly choose to do.", "Will Durant"),
    ("Freedom is not free, and history often demands a steep price.", "Toni Morrison"),
    ("Memory is a tricky narrator that edits the past to suit the present.", "Kazuo Ishiguro"),
    ("Love requires vulnerability even when there are no guarantees.", "C.S. Lewis"),
    ("Curiosity leads us into trouble, yet also into discovery.", "Lewis Carroll"),
    ("A good book is a mirror that shows what is already inside you.", "Carlos Ruiz Zafón"),
    ("The truth rarely arrives pure and simple.", "Oscar Wilde"),
    ("Silence often speaks louder than hurried explanations.", "Ernest Hemingway"),
    ("Every journey begins with a single deliberate step.", "Lao Tzu"),
    ("Wisdom grows when we admit how little we actually know.", "Socrates"),
    ("Nature remains indifferent to human drama, yet endlessly inspiring.", "Henry David Thoreau"),
    ("Loyalty is tested most sharply when it costs you something.", "Alexandre Dumas"),
    ("Change is inevitable, though growth remains a choice.", "Octavia E. Butler"),
    ("Stories help us make sense of a chaotic world.", "Chimamanda Ngozi Adichie"),
    ("Pride often blinds us to the value standing right beside us.", "Jane Austen"),
    ("A shared meal can bridge divides that arguments widen.", "Gabriel García Márquez"),
    ("Even ruins can become the foundation for something new.", "Victor Hugo"),
    ("Patience turns impossible waiting into quiet preparation.", "Jane Austen"),
    ("What we hide in darkness usually grows heavier over time.", "Nathaniel Hawthorne"),
    ("True strength shows in gentleness rather than force.", "Fyodor Dostoevsky"),
    ("Tomorrow is another day with a fresh slate of possibilities.", "Margaret Mitchell"),
    ("I am going to make an offer that cannot be refused.", "Don Vito Corleone"),
    ("May the Force be a steady guide on your path.", "Han Solo"),
    ("Here is looking at you, kid, across all the years.", "Rick Blaine"),
    ("You are going to need a much bigger boat.", "Chief Martin Brody"),
    ("There is no place quite like home.", "Dorothy Gale"),
    ("Keep your friends close, and keep an even closer eye on your rivals.", "Michael Corleone"),
    ("You cannot handle the blunt truth.", "Colonel Nathan R. Jessup"),
    ("Show me the money and prove your commitment.", "Rod Tidwell"),
    ("Life is like a box of chocolates because you never know what you will get.", "Forrest Gump"),
    ("I will be back after taking care of business.", "The Terminator"),
    ("Nobody puts a dance partner in a corner.", "Johnny Castle"),
    ("Houston, we have encountered a serious problem.", "Jim Lovell"),
    ("To infinity and far beyond what seems possible.", "Buzz Lightyear"),
    ("Why so serious about a grin?", "The Joker"),
    ("I see people who do not realize they are already gone.", "Cole Sear"),
    ("Carpe diem: seize the day and make your life extraordinary.", "John Keating"),
    ("You had me at hello.", "Dorothy Boyd"),
    ("I am the king of the world in this triumphant moment.", "Jack Dawson"),
    ("Elementary logic makes the solution obvious, my dear friend.", "Sherlock Holmes"),
    ("May the odds stay ever in your favor.", "Effie Trinket"),
    ("With great power comes serious responsibility.", "Uncle Ben"),
    ("Just keep swimming forward when the current gets tough.", "Dory"),
    ("Do or do not; there is no half-hearted try.", "Yoda"),
    ("I am not locked in here with you; you are locked in here with me.", "Rorschach"),
    ("We are going to need more speed to reach eighty-eight.", "Dr. Emmett Brown"),
    ("Sometimes the only winning move is not to play the game.", "Joshua (WOPR)"),
    ("I feel the need for speed at high altitude.", "Pete 'Maverick' Mitchell"),
    ("Forget it; this place is not worth the trouble.", "Lawrence Walsh"),
    ("Say hello to my little friend before things escalate.", "Tony Montana"),
    ("Life finds a way past every barrier we build.", "Dr. Ian Malcolm"),
    ("If you build it, people will eventually come.", "The Voice"),
    ("Roads? Where we are going, we do not need roads.", "Dr. Emmett Brown"),
    ("You are a wizard, with a destiny waiting to unfold.", "Rubeus Hagrid"),
    ("I am inevitable, no matter how hard you resist.", "Thanos"),
    ("I love you three thousand and then some.", "Tony Stark"),
    ("Wakanda will rise up and endure forever.", "T'Challa"),
    ("Get busy living or get busy dying.", "Andy Dufresne"),
    ("Hope is a good thing, maybe the best thing, and good things never die.", "Andy Dufresne"),
    ("In case I do not see you again: good afternoon, good evening, and good night.", "Truman Burbank"),
    ("They may take our lives, but they will never take our freedom.", "William Wallace"),
    ("A wizard arrives precisely when intended, never early or late.", "Gandalf"),
    ("My precious treasure is all I care about.", "Gollum"),
    ("Why are we falling? So we can learn how to pick ourselves up.", "Thomas Wayne"),
    ("Dreams feel real while we are inside them.", "Dom Cobb"),
    ("Keep moving forward toward whatever comes next.", "Lewis"),
    ("Adventure is out there waiting for anyone bold enough to look.", "Ellie Fredricksen"),
    ("The first rule of the club is not talking about the club.", "Tyler Durden"),
    ("I am not a smart man, yet I know what love feels like.", "Forrest Gump"),
    ("After all this time? Always.", "Severus Snape"),
    ("Fear is the mind-killer that brings total obliteration.", "Frank Herbert"),
    ("The spice must keep flowing across the desert.", "Frank Herbert"),
    ("Resistance is futile when assimilated into the collective.", "Michael Piller"),
    ("I have seen things you people would scarcely believe.", "Hampton Fancher & David Peoples"),
    ("All those moments will be lost in time like tears in rain.", "David Peoples & Rutger Hauer"),
    ("The answer to the ultimate question is forty-two.", "Douglas Adams"),
    ("Do not panic, and keep a towel handy.", "Douglas Adams"),
    ("Space is big—really, mind-bogglingly big.", "Douglas Adams"),
    ("A dragon is not a slave, nor a simple beast.", "George R.R. Martin"),
    ("Winter is approaching with harsh winds and long nights.", "George R.R. Martin"),
    ("What is dead may never die, yet rises harder and stronger.", "George R.R. Martin"),
    ("All men must serve some purpose or master.", "George R.R. Martin"),
    ("The sky above the port looked like a television tuned to a dead channel.", "William Gibson"),
    ("The future is already here, just not evenly distributed.", "William Gibson"),
    ("We are made of star stuff contemplating itself.", "Carl Sagan"),
    ("Somewhere, something incredible is waiting to be known.", "Carl Sagan"),
    ("Given enough eyeballs, every bug becomes shallow.", "Eric S. Raymond"),
    ("Any sufficiently advanced technology looks like magic.", "Arthur C. Clarke"),
    ("I must not fear; I will face my fear and let it pass through me.", "Frank Herbert"),
    ("Memory can be implanted, yet identity still matters.", "Philip K. Dick"),
    ("A ship in harbor is safe, though ships were not built for that.", "John A. Shedd"),
    ("Time is a flat circle where events recur.", "Nic Pizzolatto"),
    ("The universe is under no obligation to make sense to us.", "Neil deGrasse Tyson"),
    ("We are all stories in the end, so make yours a good one.", "Steven Moffat"),
    ("Dying is just another big adventure.", "J.M. Barrie"),
    ("Magic always comes with a price or a catch.", "Edward Kitsis & Adam Horowitz"),
    ("Words are pale shadows compared to lived experience.", "Patrick Rothfuss"),
    ("A library is a quiet universe of voices.", "Jorge Luis Borges"),
    ("Nothing is ever truly forgotten once written down.", "Neil Gaiman"),
    ("Sometimes the monster is the person we refuse to forgive.", "Mary Shelley"),
    ("A single spark can ignite an entire forest.", "Suzanne Collins"),
    ("Surviving the storm is only the first step.", "N.K. Jemisin"),
    ("Every map leaves out something important.", "Ursula K. Le Guin"),
    ("Trust is earned in small moments, not grand speeches.", "Brandon Sanderson"),
    ("The truth hides behind convenient illusions.", "Ray Bradbury"),
    ("A promise made in haste often tests us later.", "Robin Hobb"),
    ("Even shadows need light to exist.", "Terry Pratchett"),
    ("We build walls to protect ourselves and end up trapped inside.", "Ursula K. Le Guin"),
    ("A second chance rarely looks like the first one.", "Ted Chiang"),
    ("Every choice branches into a different version of tomorrow.", "Blake Crouch"),
    ("Grief is simply love with nowhere left to land.", "Jamie Anderson"),
    ("Stillness reveals what noise drowns out.", "Hermann Hesse"),
    ("The hardest battles happen inside our own heads.", "Haruki Murakami"),
    ("A song can carry a memory longer than stone.", "Madeline Miller"),
    ("Light travels faster than rumors, yet rumors travel farther.", "Terry Pratchett"),
    ("We are only as strong as the bonds we keep.", "Becky Chambers"),
    ("Sometimes letting go is the bravest move.", "Kazuo Ishiguro"),
    ("A spark of hope can outlast a long winter.", "C.S. Lewis"),
    ("The end of one chapter clears space for the next.", "Margaret Atwood"),
    ("Keep looking up even when the road is rough.", "Andy Weir"),
    ("The early bird catches the worm.", "Proverb"),
    ("Actions speak louder than words.", "Proverb"),
    ("Where there's a will, there's a way.", "Proverb"),
    ("A rolling stone gathers no moss.", "Proverb"),
    ("Practice makes perfect.", "Proverb"),
    ("Every cloud has a silver lining.", "Proverb"),
    ("Don't count your chickens before they hatch.", "Proverb"),
    ("Look before you leap.", "Proverb"),
    ("A stitch in time saves nine.", "Proverb"),
    ("Rome wasn't built in a day.", "Proverb"),
    ("Fortune favors the bold.", "Proverb"),
    ("Honesty is the best policy.", "Proverb"),
    ("Two wrongs don't make a right.", "Proverb"),
    ("Birds of a feather flock together.", "Proverb"),
    ("Better late than never.", "Proverb"),
    ("Slow and steady wins the race.", "Proverb"),
    ("The best things in life are free.", "Proverb"),
    ("Curiosity killed the cat.", "Proverb"),
    ("Many hands make light work.", "Proverb"),
    ("When in Rome, do as the Romans do.", "Proverb"),
    ("All that glitters is not gold.", "Proverb"),
    ("You can't judge a book by its cover.", "Proverb"),
    ("The grass is always greener on the other side.", "Proverb"),
    ("Haste makes waste.", "Proverb"),
    ("Laughter is the best medicine.", "Proverb"),
    ("Pride comes before a fall.", "Proverb"),
    ("Out of sight, out of mind.", "Proverb"),
    ("Beggars can't be choosers.", "Proverb"),
    ("Great minds think alike.", "Proverb"),
    ("Easy come, easy go.", "Proverb"),
    ("A picture is worth a thousand words.", "Proverb"),
    ("Don't put all your eggs in one basket.", "Proverb"),
    ("The squeaky wheel gets the grease.", "Proverb"),
    ("Too many cooks spoil the broth.", "Proverb"),
    ("Absence makes the heart grow fonder.", "Proverb"),
    ("An apple a day keeps the doctor away.", "Proverb"),
    ("Beauty is in the eye of the beholder.", "Proverb"),
    ("Don't bite the hand that feeds you.", "Proverb"),
    ("If at first you don't succeed, try, try again.", "Proverb"),
    ("Necessity is the mother of invention.", "Proverb"),
]
categories = ["Mixed", "Proverbs", "Quotes"]

difficulties = {"Easy": 4, "Medium": 2, "Hard": 1}

def make_cipher():
    letters = list(string.ascii_uppercase)
    while True:
        shuffled = letters[:]
        random.shuffle(shuffled)
        if all(a != b for a, b in zip(letters, shuffled)):
            return dict(zip(letters, shuffled))

panel_w = 1200
cell_w = 36
box_h = 35
row_h = 75
author_gap = 14
corn_y = 220
side_margin = 130
BG = (30, 33, 43)
text_c = (0, 0, 0)
muted_c = (114, 118, 133)
accent_c = (130, 107, 156)
solved_c = (80, 190, 130)
cell_bg = (245, 245, 250)
cell_active = (190, 215, 255)
cell_selected = (255, 224, 120)
cell_wrong = (255, 160, 160)
cell_given = (200, 230, 205)
cell_done = (170, 225, 190)
border_c = (60, 65, 85)
ink_c = (30, 33, 43)
dup_c = (190, 50, 50)

def wrap(text, max_chars):
    lines, cur = [], ""
    for word in text.split(" "):
        if cur and len(cur) + 1 + len(word) > max_chars:
            lines.append(cur)
            cur = word
        else:
            cur = word if not cur else cur + " " + word
    lines.append(cur)
    return lines

def wrap_pixels(text, font, max_width):
    lines, cur = [], ""
    for word in text.split(" "):
        trial = word if not cur else cur + " " + word
        if cur and font.size(trial)[0] > max_width:
            lines.append(cur)
            cur = word
        else:
            cur = trial
    lines.append(cur)
    return lines

class Cryptogram:
    def __init__(self, title="Cryptogram"):
        self.big_font = pygame.font.Font("Berylium Bd.otf", 40)
        self.letter_font = pygame.font.Font("Berylium Rg.otf", 30)
        self.cipher_font = pygame.font.Font("Berylium Rg.otf", 23)
        self.head_font = pygame.font.Font("Berylium Bd.otf", 30)
        self.sub_font = pygame.font.Font("Berylium Rg.otf", 25)
        self.small = pygame.font.Font("Berylium Rg.otf", 20)
        self.help_font = pygame.font.Font("Berylium Rg.otf", 18)

        self.category = "Mixed"
        self.difficulty = "Medium"
        self.popup_buttons = []
        self.new_puzzle()

    def new_puzzle(self):
        if self.category == "Proverbs":
            pool = [q for q in quotes if q[1] == "Proverb"]
        elif self.category == "Quotes":
            pool = [q for q in quotes if q[1] != "Proverb"]
        else:
            pool = quotes
        self.text, self.author = random.choice(pool)
        self.display_text = self.text
        self.text = self.text.upper()
        self.credit = "- " + self.author.upper()
        self.cipher = make_cipher()
        self.decode = {self.cipher[ch]: ch for ch in set(self.text + self.credit)
                       if ch in string.ascii_uppercase}

        self.guess = {}
        self.given = set()
        count = min(difficulties[self.difficulty], len(self.decode) - 3)
        for c in random.sample(sorted(self.decode), count):
            self.guess[c] = self.decode[c]
            self.given.add(c)

        self.show_wrong = False
        self.solved = False
        self.show_popup = False
        self.elapsed = 0.0
        self.update_layout(panel_w)
        self.sel = 0
        for n in range(len(self.slots)):
            if self.slot_coded(n) not in self.guess:
                self.sel = n
                break

    def save_state(self):
        if self.solved:
            return None
        return {"category": self.category, "difficulty": self.difficulty,
                "text": self.display_text, "author": self.author, "cipher": self.cipher,
                "guess": self.guess, "given": sorted(self.given),
                "sel": self.sel, "elapsed": self.elapsed}

    def load_state(self, data):
        self.category = data["category"]
        self.difficulty = data["difficulty"]
        if self.difficulty not in difficulties:
            raise ValueError("unknown difficulty")
        self.display_text = data["text"]
        self.author = data["author"]
        self.text = self.display_text.upper()
        self.credit = "- " + self.author.upper()
        self.cipher = data["cipher"]
        if sorted(self.cipher) != list(string.ascii_uppercase):
            raise ValueError("bad cipher")
        self.decode = {self.cipher[ch]: ch for ch in set(self.text + self.credit)
                       if ch in string.ascii_uppercase}
        self.guess = dict(data["guess"])
        self.given = set(data["given"])
        self.elapsed = data["elapsed"]
        self.show_wrong = False
        self.solved = False
        self.show_popup = False
        self.update_layout(panel_w)
        self.sel = data["sel"]
        if not 0 <= self.sel < len(self.slots):
            raise ValueError("saved letter isn't in the puzzle")

    def next_category(self):
        self.category = categories[(categories.index(self.category) + 1) % len(categories)]
        self.new_puzzle()

    def next_difficulty(self):
        names = list(difficulties)
        self.difficulty = names[(names.index(self.difficulty) + 1) % len(names)]
        self.new_puzzle()

    def update_layout(self, w):
        self.layout_w = w
        max_chars = (w - 2 * side_margin) // cell_w
        quote_lines = wrap(self.text, max_chars)
        lines = quote_lines + wrap(self.credit, max_chars)
        self.lines = lines
        self.chars = []
        self.slots = []
        for li, line in enumerate(lines):
            x0 = (w - len(line) * cell_w) // 2
            top = corn_y + li * row_h + (author_gap if li >= len(quote_lines) else 0)
            for i, ch in enumerate(line):
                if ch == " ":
                    continue
                rect = pygame.Rect(x0 + i * cell_w, top, cell_w, row_h - 20)
                if ch in string.ascii_uppercase:
                    self.slots.append(len(self.chars))
                    self.chars.append((ch, self.cipher[ch], rect, li))
                else:
                    self.chars.append((ch, ch, rect, li))

    def slot_coded(self, n):
        return self.chars[self.slots[n]][1]

    def check_solved(self):
        was_solved = self.solved
        self.solved = all(self.guess.get(c) == p for c, p in self.decode.items())
        if self.solved and not was_solved:
            self.show_popup = True

    def advance(self):
        n = len(self.slots)
        for step in range(1, n + 1):
            k = (self.sel + step) % n
            if self.slot_coded(k) not in self.guess:
                self.sel = k
                return

    def move_vertical(self, direction):
        cur = self.chars[self.slots[self.sel]]
        target_line = cur[3] + direction
        best = None
        for n, ci in enumerate(self.slots):
            if self.chars[ci][3] == target_line:
                dist = abs(self.chars[ci][2].centerx - cur[2].centerx)
                if best is None or dist < best[0]:
                    best = (dist, n)
        if best:
            self.sel = best[1]

    def type_letter(self, ch):
        coded = self.slot_coded(self.sel)
        if coded in self.given:
            self.sel = min(self.sel + 1, len(self.slots) - 1)
            return
        self.guess[coded] = ch.upper()
        self.show_wrong = False
        self.check_solved()
        if not self.solved:
            self.advance()

    def erase(self):
        coded = self.slot_coded(self.sel)
        if coded in self.guess and coded not in self.given:
            del self.guess[coded]
            self.show_wrong = False
        elif self.sel > 0:
            self.sel -= 1

    def hint(self):
        coded = self.slot_coded(self.sel)
        if coded not in self.given:
            self.guess[coded] = self.decode[coded]
            self.given.add(coded)
            self.show_wrong = False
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

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not self.solved:
            for n, ci in enumerate(self.slots):
                if self.chars[ci][2].collidepoint(event.pos):
                    self.sel = n

        elif event.type == pygame.KEYDOWN:
            key = event.key
            if key == pygame.K_F2:
                self.new_puzzle()
            elif key == pygame.K_F3:
                self.next_category()
            elif key == pygame.K_F4:
                self.next_difficulty()
            elif self.solved:
                return
            elif key == pygame.K_F1:
                self.hint()
            elif key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                self.show_wrong = True
            elif key in (pygame.K_BACKSPACE, pygame.K_DELETE):
                self.erase()
            elif key == pygame.K_LEFT:
                self.sel = max(0, self.sel - 1)
            elif key == pygame.K_RIGHT:
                self.sel = min(len(self.slots) - 1, self.sel + 1)
            elif key == pygame.K_UP:
                self.move_vertical(-1)
            elif key == pygame.K_DOWN:
                self.move_vertical(1)
            elif len(event.unicode) == 1 and event.unicode.isascii() and event.unicode.isalpha():
                self.type_letter(event.unicode)

    def update(self, dt):
        if not self.solved:
            self.elapsed += dt

    def draw(self, screen):
        w, h = screen.get_size()
        if w != self.layout_w:
            self.update_layout(w)
        sel_char = self.slots[self.sel]
        sel_coded = self.slot_coded(self.sel)
        counts = collections.Counter(self.guess.values())

        for idx, (plain, coded, rect, li) in enumerate(self.chars):
            box = pygame.Rect(rect.x + 2, rect.y, cell_w - 4, box_h)
            if plain not in string.ascii_uppercase:
                text = self.letter_font.render(plain, True, text_c)
                screen.blit(text, text.get_rect(center=box.center))
                continue
            guess = self.guess.get(coded, "")
            if self.solved:
                color = cell_done
            elif idx == sel_char:
                color = cell_selected
            elif self.show_wrong and guess and guess != self.decode[coded]:
                color = cell_wrong
            elif coded == sel_coded:
                color = cell_active
            elif coded in self.given:
                color = cell_given
            else:
                color = cell_bg
            pygame.draw.rect(screen, color, box, border_radius=6)
            pygame.draw.rect(screen, border_c, box, 1, border_radius=6)
            if guess:
                ink = dup_c if counts[guess] > 1 and not self.solved else ink_c
                text = self.letter_font.render(guess, True, ink)
                screen.blit(text, text.get_rect(center=(box.centerx, box.centery)))
            code = self.cipher_font.render(coded, True, muted_c)
            screen.blit(code, code.get_rect(center=(box.centerx, box.bottom + 16)))

        used = set(self.guess.values())
        x = (w - 26 * 26) // 2
        for letter in string.ascii_uppercase:
            text = self.small.render(letter, True, muted_c if letter in used else text_c)
            screen.blit(text, text.get_rect(center=(x + 13, h - 100)))
            x += 26

        line1 = "Click a letter, then type your guess  |  Backspace: erase  |  Arrows: move  |  Enter: check"
        line2 = f"F1: hint  |  F2: new puzzle  |  F3: change category (current: {self.category.lower()})  |  F4: change difficulty (current: {self.difficulty.lower()})  |  Esc: back"
        screen.blit(self.help_font.render(line1, True, muted_c), (25, h - 62))
        screen.blit(self.help_font.render(line2, True, muted_c), (25, h - 36))

        if self.show_popup:
            self.draw_popup(screen)

    def draw_popup(self, screen):
        w, h = screen.get_size()

        dim = pygame.Surface((w, h), pygame.SRCALPHA)
        dim.fill((0, 0, 0, 150))
        screen.blit(dim, (0, 0))

        box_w = 580
        quote_lines = wrap_pixels(f"'{self.display_text}'", self.head_font, box_w - 80)
        line_h = self.head_font.get_linesize()
        block_h = len(quote_lines) * line_h + 10 + line_h

        box = pygame.Rect(0, 0, box_w, max(420, block_h + 105 + 75))
        box.center = (w // 2, h // 2)
        pygame.draw.rect(screen, cell_bg, box, border_radius=18)
        pygame.draw.rect(screen, solved_c, box, 4, border_radius=18)

        title = self.big_font.render(f"{self.difficulty} {self.category} Puzzle Solved!", True, solved_c)
        screen.blit(title, title.get_rect(center=(box.centerx, box.y + 65)))
        top, bottom = box.y + 105, box.bottom - 75
        y = top + max(0, (bottom - top - block_h) // 2)
        for line in quote_lines:
            text = self.head_font.render(line, True, accent_c)
            screen.blit(text, text.get_rect(midtop=(box.centerx, y)))
            y += line_h
        author = self.head_font.render(f"- {self.author}", True, accent_c)
        screen.blit(author, author.get_rect(midtop=(box.centerx, y + 10)))
        subtext = self.sub_font.render("Press F2 for a new puzzle or Esc to exit", True, solved_c)
        screen.blit(subtext, subtext.get_rect(center=(box.centerx, box.bottom - 45)))