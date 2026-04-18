import pygame
import sys
import random

pygame.init()

WIDTH, HEIGHT = 900, 700
SCREEN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("PyCode Puzzle - Game Koding Python")

COLORS = {
    'bg': (13, 17, 23),
    'card': (22, 27, 34),
    'accent': (88, 166, 255),
    'green': (63, 185, 80),
    'red': (248, 81, 73),
    'yellow': (210, 153, 34),
    'text': (201, 209, 217),
    'text_secondary': (139, 148, 158),
    'keyword': (255, 123, 114),
    'string': (165, 214, 255),
    'function': (210, 168, 255),
    'number': (121, 192, 255),
    'comment': (139, 148, 158),
    'builtin': (255, 166, 87),
    'border': (48, 54, 61)
}

FONT_TITLE = pygame.font.Font(None, 48)
FONT_SUB = pygame.font.Font(None, 36)
FONT_BODY = pygame.font.Font(None, 28)
FONT_CODE = pygame.font.SysFont("consolas", 22)

class Game:
    def __init__(self):
        self.questions = self.load_questions()
        self.current_level = 1
        self.current_q = 0
        self.lives = 3
        self.score = 0
        self.state = 'playing'
        self.selected_answer = None
        self.show_explanation = False
        self.answered = False
    
    def load_questions(self):
        return [
            {
                'level': 1,
                'code': 'print("Halo Dunia!")',
                'options': ['print("Halo Dunia!")', 'echo "Halo Dunia!"', 'printf("Halo Dunia!")', 'print Halo Dunia!'],
                'correct': 0,
                'explanation': 'Fungsi print() di Python digunakan untuk menampilkan output ke layar.'
            },
            {
                'level': 1,
                'code': 'nama = "Budi"\nprint(?)',
                'options': ['nama', '"nama"', '$nama', '{nama}'],
                'correct': 0,
                'explanation': 'Variabel diakses langsung dengan menuliskan namanya tanpa tanda kutip.'
            },
            {
                'level': 1,
                'code': '___("Belajar Python")',
                'options': ['print', 'echo', 'write', 'output'],
                'correct': 0,
                'explanation': 'print adalah fungsi untuk menampilkan output di Python.'
            },
            {
                'level': 2,
                'code': 'a = 5\nb = 3\nprint(a + b)',
                'options': ['8', '53', '5 + 3', 'Error'],
                'correct': 0,
                'explanation': 'Operator + pada angka berfungsi sebagai penjumlahan matematika.'
            },
            {
                'level': 2,
                'code': 'x = 20\ny = 4\nprint(x * y)',
                'options': ['80', '204', '24', 'x * y'],
                'correct': 0,
                'explanation': 'Operator * adalah operator perkalian di Python.'
            },
            {
                'level': 2,
                'code': 'buah = ["Apel", "Mangga", "Jeruk"]\nprint(?)',
                'options': ['buah[0]', '"buah"', '0', 'Apel'],
                'correct': 0,
                'explanation': 'Indeks list di Python dimulai dari 0.'
            },
            {
                'level': 3,
                'code': 'for i in range(5):\n    print(i)',
                'options': ['0 1 2 3 4', '1 2 3 4 5', '0 1 2 3', '5'],
                'correct': 0,
                'explanation': 'range(5) menghasilkan 0, 1, 2, 3, 4 (tidak termasuk 5).'
            },
            {
                'level': 3,
                'code': 'if x > 10:\n    print("Besar")',
                'options': ['x = 15', 'x = "10"', 'x = 5', 'x > 10'],
                'correct': 0,
                'explanation': 'Untuk menjalankan blok if, x harus lebih besar dari 10.'
            },
            {
                'level': 3,
                'code': 'i = 0\nwhile i < 3:\n    i += ?',
                'options': ['1', 'i++', '++i', 'i + 1'],
                'correct': 0,
                'explanation': 'Python tidak memiliki operator ++, gunakan += untuk increment.'
            },
            {
                'level': 4,
                'code': 'text = "python"\nprint(text.upper())',
                'options': ['PYTHON', 'python', 'Python', 'Error'],
                'correct': 0,
                'explanation': '.upper() mengubah semua karakter menjadi huruf besar.'
            },
            {
                'level': 4,
                'code': 'data = [3, 1, 4, 1, 5]\ndata.sort()\nprint(data)',
                'options': ['[1, 1, 3, 4, 5]', '[3, 1, 4, 1, 5]', '[5, 4, 3, 1, 1]', 'Error'],
                'correct': 0,
                'explanation': 'sort() mengurutkan list secara ascending (kecil ke besar).'
            },
            {
                'level': 4,
                'code': 'nama = "Budi"\nprint("Halo " + ?)',
                'options': ['nama', '"Budi"', '{nama}', '$nama'],
                'correct': 0,
                'explanation': 'Operator + bisa menggabungkan string dengan variabel string.'
            },
            {
                'level': 5,
                'code': 'def sapa(?):\n    print("Halo " + nama)',
                'options': ['nama', '"nama"', '(nama)', '$nama'],
                'correct': 0,
                'explanation': 'Parameter fungsi didefinisikan dalam tanda kurung setelah nama fungsi.'
            },
            {
                'level': 5,
                'code': 'def tambah(a, b):\n    return ?\nprint(tambah(3, 4))',
                'options': ['a + b', '"a + b"', 'a+b', 'a + b'],
                'correct': 0,
                'explanation': 'return mengembalikan hasil penjumlahan a + b = 7.'
            },
            {
                'level': 5,
                'code': 'f = lambda x: x * 2\nprint(f(?))',
                'options': ['5', 'lambda', 'x', 'x * 2'],
                'correct': 0,
                'explanation': 'Lambda disimpan ke variabel f, dipanggil dengan f(5) = 10.'
            },
            {
                'level': 6,
                'code': 'try:\n    x = 10 / 0\nexcept ZeroDivisionError:\n    print("Error")',
                'options': ['Error', 'Infinity', '10', '0'],
                'correct': 0,
                'explanation': 'ZeroDivisionError ditangkap oleh except block.'
            },
            {
                'level': 6,
                'code': 'try:\n    x = int("abc")\nexcept ?:\n    print("Gagal")',
                'options': ['ValueError', 'TypeError', 'Error', 'Exception'],
                'correct': 0,
                'explanation': 'ValueError terjadi karena "abc" bukan angka valid.'
            },
            {
                'level': 6,
                'code': 'data = {"nama": "Budi", "usia": 20}\nprint(data["nama"])',
                'options': ['Budi', 'nama', 'usia', '20'],
                'correct': 0,
                'explanation': 'Dictionary diakses menggunakan key dalam tanda kurung siku.'
            },
            {
                'level': 7,
                'code': 'class Mobil:\n    def __init__(?, merek):\n        self.merek = merek',
                'options': ['self', 'this', 'mobil', 'cls'],
                'correct': 0,
                'explanation': 'self adalah parameter pertama yang merujuk ke instance objek.'
            },
            {
                'level': 7,
                'code': 'class Hewan:\n    def suara(self):\n        print("Suara")\nkucing = Hewan()\nkucing.suaRa()',
                'options': ['Suara', 'Error', 'Hewan', 'None'],
                'correct': 1,
                'explanation': 'Method suara() dipanggil dengan .suara(), bukan .suaRa().'
            },
            {
                'level': 7,
                'code': 'from functools import lru_cache\n@lru_cache(maxsize=None)\ndef fib(n):\n    if n <= 1: return n\n    return fib(n-1) + fib(n-2)',
                'options': ['@lru_cache(maxsize=None)', '@cache', '@memoize', '@cached'],
                'correct': 0,
                'explanation': '@lru_cache adalah decorator untuk memoization.'
            },
            {
                'level': 8,
                'code': 'with open("test.txt", "w") as f:\n    f.write("Halo")\nprint("Selesai")',
                'options': ['Selesai', 'Error', 'Halo', 'None'],
                'correct': 0,
                'explanation': 'Context manager memastikan file ditutup otomatis.'
            },
            {
                'level': 8,
                'code': 'import json\ndata = {"nama": "Budi"}\njson_str = json.dumps(?)',
                'options': ['data', '"nama": "Budi"', '{"nama": "Budi"}', 'json'],
                'correct': 0,
                'explanation': 'json.dumps() mengkonversi dictionary ke JSON string.'
            },
            {
                'level': 8,
                'code': 'from dataclasses import dataclass\n@?\nclass Person:\n    nama: str\n    usia: int = 0',
                'options': ['dataclass', 'class', 'record', 'model'],
                'correct': 0,
                'explanation': '@dataclass otomatis membuat __init__, __repr__, __eq__.'
            },
            {
                'level': 9,
                'code': 'from enum import Enum\nclass Warna(Enum):\n    MERAH = "#FF0000"\nprint(Warna.MERAH.value)',
                'options': ['#FF0000', 'MERAH', 'Warna.MERAH', '0'],
                'correct': 0,
                'explanation': '.value mengambil nilai asli dari Enum member.'
            },
            {
                'level': 9,
                'code': 'from abc import ABC, abstractmethod\nclass Shape(?):\n    @abstractmethod\n    def area(self): pass',
                'options': ['ABC', 'abstract', 'Interface', 'Base'],
                'correct': 0,
                'explanation': 'Class yang inherit ABC menjadi abstract class.'
            },
            {
                'level': 9,
                'code': 'import collections\ndata = ["a", "b", "a", "c", "b"]\nhitung = Counter(data)\nprint(hitung["a"])',
                'options': ['2', '1', '3', 'Error'],
                'correct': 0,
                'explanation': 'Counter menghitung kemunculan - "a" muncul 2 kali.'
            },
            {
                'level': 10,
                'code': 'import re\ntext = "Harga: 100000"\nangka = re.findall(?, text)',
                'options': [r'\\d+', '"\\d+"', '[0-9]', 'number'],
                'correct': 0,
                'explanation': 'r"\\d+" mencocokkan satu atau lebih digit.'
            },
            {
                'level': 10,
                'code': 'import hashlib\ns = "hello"\nh = sha256(s.encode()).hexdigest()\nprint(len(h))',
                'options': ['64', '32', '16', '128'],
                'correct': 0,
                'explanation': 'SHA256 menghasilkan 64 karakter hexadecimal.'
            },
            {
                'level': 10,
                'code': 'import sqlite3\nconn = sqlite3.connect(?)',
                'options': [':memory:', '"database.db"', 'temp', 'RAM'],
                'correct': 0,
                'explanation': ':memory: membuat database SQLite di RAM (tidak ke file).'
            }
        ]
    
    def get_level_questions(self, level):
        return [q for q in self.questions if q['level'] == level]
    
    def get_current_question(self):
        level_questions = self.get_level_questions(self.current_level)
        if self.current_q < len(level_questions):
            return level_questions[self.current_q]
        return None
    
    def check_answer(self, option_idx):
        question = self.get_current_question()
        if not question:
            return
        
        self.answered = True
        self.selected_answer = option_idx
        
        if option_idx == question['correct']:
            self.score += 10 * self.current_level
        else:
            self.lives -= 1
        
        self.show_explanation = True
    
    def next_question(self):
        level_questions = self.get_level_questions(self.current_level)
        self.current_q += 1
        
        if self.current_q >= len(level_questions):
            self.current_level += 1
            self.current_q = 0
            
            if self.current_level > 10:
                self.state = 'victory'
                return
        
        if self.lives <= 0:
            self.state = 'gameover'
            return
        
        self.answered = False
        self.selected_answer = None
        self.show_explanation = False
    
    def reset_game(self):
        self.current_level = 1
        self.current_q = 0
        self.lives = 3
        self.score = 0
        self.state = 'playing'
        self.answered = False
        self.selected_answer = None
        self.show_explanation = False


def draw_text(screen, text, font, color, x, y, center=False):
    surface = font.render(text, True, color)
    if center:
        rect = surface.get_rect(center=(x, y))
        screen.blit(surface, rect)
    else:
        screen.blit(surface, (x, y))


def draw_button(screen, text, x, y, w, h, color, hover_color, clicked=False):
    mouse = pygame.mouse.get_pos()
    rect = pygame.Rect(x, y, w, h)
    
    if rect.collidepoint(mouse):
        pygame.draw.rect(screen, hover_color, rect, border_radius=8)
    else:
        pygame.draw.rect(screen, color, rect, border_radius=8)
    
    pygame.draw.rect(screen, COLORS['border'], rect, 2, border_radius=8)
    
    draw_text(screen, text, FONT_BODY, COLORS['text'], x + w//2, y + h//2, center=True)
    return rect


def draw_code_block(screen, code, x, y):
    pygame.draw.rect(screen, COLORS['bg'], (x, y, WIDTH - 40, 120), border_radius=12)
    pygame.draw.rect(screen, COLORS['border'], (x, y, WIDTH - 40, 120), 2, border_radius=12)
    
    lines = code.split('\n')
    for i, line in enumerate(lines):
        draw_text(screen, line, FONT_CODE, COLORS['text'], x + 20, y + 20 + i * 30)


def draw_options(screen, options, correct_idx, selected_idx, answered):
    start_y = 380
    spacing = 80
    
    for i, opt in enumerate(options):
        x = 40
        y = start_y + i * spacing
        
        color = COLORS['card']
        border_color = COLORS['border']
        
        if answered:
            if i == correct_idx:
                color = (63, 185, 80, 50)
                border_color = COLORS['green']
            elif i == selected_idx and i != correct_idx:
                color = (248, 81, 73, 50)
                border_color = COLORS['red']
        
        rect = pygame.Rect(x, y, WIDTH - 80, 60)
        s = pygame.Surface((rect.width, rect.height), pygame.SRCALPHA)
        s.fill(color)
        screen.blit(s, (x, y))
        
        pygame.draw.rect(screen, border_color, rect, 2, border_radius=8)
        
        draw_text(screen, opt, FONT_CODE, COLORS['text'], x + 20, y + 20)
    
    return [pygame.Rect(40, start_y + i * spacing, WIDTH - 80, 60) for i in range(len(options))]


def draw_hearts(screen, lives):
    for i in range(3):
        if i < lives:
            draw_text(screen, "❤️", FONT_SUB, COLORS['red'], WIDTH - 100 + i * 35, 30)
        else:
            draw_text(screen, "🤍", FONT_SUB, COLORS['text_secondary'], WIDTH - 100 + i * 35, 30)


def main():
    clock = pygame.time.Clock()
    game = Game()
    
    while True:
        SCREEN.fill(COLORS['bg'])
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.MOUSEBUTTONDOWN:
                if game.state == 'playing' and not game.show_explanation:
                    question = game.get_current_question()
                    option_rects = draw_options(SCREEN, question['options'], question['correct'], game.selected_answer, False)
                    
                    for i, rect in enumerate(option_rects):
                        if rect.collidepoint(event.pos):
                            game.check_answer(i)
                            break
                
                elif game.show_explanation:
                    game.next_question()
                
                elif game.state in ['gameover', 'victory']:
                    game.reset_game()
        
        if game.state == 'playing':
            question = game.get_current_question()
            if not question:
                game.state = 'victory'
            else:
                draw_text(SCREEN, f"Level {game.current_level}", FONT_SUB, COLORS['accent'], 40, 30)
                draw_text(SCREEN, f"Soal {game.current_q + 1}/3", FONT_BODY, COLORS['text_secondary'], 40, 65)
                
                progress = (game.current_level / 10) * (WIDTH - 100)
                pygame.draw.rect(SCREEN, COLORS['card'], (40, 95, WIDTH - 80, 8), border_radius=4)
                pygame.draw.rect(SCREEN, COLORS['accent'], (40, 95, progress, 8), border_radius=4)
                
                draw_hearts(SCREEN, game.lives)
                
                draw_text(SCREEN, "Skor:", FONT_BODY, COLORS['text_secondary'], WIDTH - 150, 65)
                draw_text(SCREEN, str(game.score), FONT_BODY, COLORS['accent'], WIDTH - 80, 65)
                
                code = question['code'].replace('___', '____').replace('?', '____')
                code_lines = []
                
                for line in code.split('\n'):
                    if '?' in line:
                        line = line.replace('?', '____')
                    code_lines.append(line)
                
                code_display = '\n'.join(code_lines)
                draw_code_block(SCREEN, code_display, 20, 140)
                
                if not game.show_explanation:
                    draw_text(SCREEN, "Pilih jawaban yang benar:", FONT_BODY, COLORS['text_secondary'], 40, 340)
                    draw_options(SCREEN, question['options'], question['correct'], game.selected_answer, False)
                else:
                    correct = question['correct']
                    draw_options(SCREEN, question['options'], correct, game.selected_answer, True)
                    
                    y = 510
                    pygame.draw.rect(SCREEN, COLORS['card'], (20, y, WIDTH - 40, 120), border_radius=12)
                    
                    if game.selected_answer == correct:
                        draw_text(SCREEN, "✓ Benar!", FONT_SUB, COLORS['green'], 40, y + 20)
                    else:
                        draw_text(SCREEN, f"✗ Salah! Jawaban: {question['options'][correct]}", FONT_SUB, COLORS['red'], 40, y + 20)
                    
                    draw_text(SCREEN, question['explanation'], FONT_BODY, COLORS['text_secondary'], 40, y + 55)
                    
                    btn_rect = pygame.Rect(WIDTH - 180, y + 90, 160, 35)
                    pygame.draw.rect(SCREEN, COLORS['accent'], btn_rect, border_radius=8)
                    draw_text(SCREEN, "Lanjut ➡️", FONT_BODY, COLORS['text'], WIDTH - 180 + 80, y + 90 + 17, center=True)
        
        elif game.state == 'gameover':
            draw_text(SCREEN, "Game Over!", FONT_TITLE, COLORS['red'], WIDTH // 2, HEIGHT // 3, center=True)
            draw_text(SCREEN, "Kamu sudah salah 3 kali", FONT_BODY, COLORS['text_secondary'], WIDTH // 2, HEIGHT // 2, center=True)
            draw_text(SCREEN, f"Skor: {game.score}", FONT_SUB, COLORS['accent'], WIDTH // 2, HEIGHT // 2 + 50, center=True)
            
            btn_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 120, 200, 50)
            pygame.draw.rect(SCREEN, COLORS['accent'], btn_rect, border_radius=8)
            draw_text(SCREEN, "Main Lagi 🔄", FONT_BODY, COLORS['text'], WIDTH // 2, HEIGHT // 2 + 145, center=True)
        
        elif game.state == 'victory':
            draw_text(SCREEN, "🎉 Selamat!", FONT_TITLE, COLORS['green'], WIDTH // 2, HEIGHT // 3, center=True)
            draw_text(SCREEN, "Kamu telah menyelesaikan semua level!", FONT_BODY, COLORS['text_secondary'], WIDTH // 2, HEIGHT // 2, center=True)
            draw_text(SCREEN, f"Skor Total: {game.score}", FONT_SUB, COLORS['accent'], WIDTH // 2, HEIGHT // 2 + 50, center=True)
            
            btn_rect = pygame.Rect(WIDTH // 2 - 100, HEIGHT // 2 + 120, 200, 50)
            pygame.draw.rect(SCREEN, COLORS['accent'], btn_rect, border_radius=8)
            draw_text(SCREEN, "Main Lagi 🔄", FONT_BODY, COLORS['text'], WIDTH // 2, HEIGHT // 2 + 145, center=True)
        
        pygame.display.flip()
        clock.tick(60)


if __name__ == "__main__":
    main()