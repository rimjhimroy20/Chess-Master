# ♟ Chess Master

> A fully functional Chess game built with **Python** and **Pygame**, featuring an AI opponent powered by the **Minimax algorithm with Alpha-Beta Pruning**.

---

## 👩‍💻 Author

**Rimjhim Roy**
[![LinkedIn](https://img.shields.io/badge/LinkedIn-rimjhimroy2005-blue?style=flat&logo=linkedin)](https://www.linkedin.com/in/rimjhimroy2005)
[![GitHub](https://img.shields.io/badge/GitHub-rimjhimroy20-black?style=flat&logo=github)](https://github.com/rimjhimroy20)

---

## 🎮 Features

- ✅ Complete chess rules — castling, en passant, pawn promotion, check & checkmate detection
- 🤖 AI opponent using **Minimax algorithm + Alpha-Beta Pruning**
- 🎯 Three difficulty levels — **Easy, Medium, Hard**
- 👥 Two-player local mode — **Play vs Friend**
- 🖥️ Clean graphical interface with move highlighting and check indicators
- 🔄 Restart or return to menu at any time during a game

---

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- pip

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/rimjhimroy20/Chess-Master.git
cd Chess-Master
```

**2. Install dependencies**
```bash
pip install pygame
```

**3. Run the game**
```bash
python chess_minimax.py
```

---

## 🕹️ How to Play

1. Launch the game — the **Main Menu** appears
2. Select a mode:
   - **🤖 Play vs Bot** — you play as White against the AI (Black)
   - **👥 Play vs Friend** — two players take turns on the same machine
3. If playing vs Bot, select a difficulty: **Easy**, **Medium**, or **Hard**
4. Click **▶ Start Game**

### In-Game Controls

| Action | Control |
|--------|---------|
| Select a piece | Left Click |
| Move a piece | Click a highlighted square |
| Restart game | Press `R` |
| Return to menu | Press `M` |
| Quit | Close window |

---

## 🧠 How the AI Works

The AI is built on three layers:

### 1. Minimax Algorithm
The AI simulates all possible future moves up to a set depth, assumes the opponent
always plays optimally, and picks the move that leads to the best possible outcome.
White tries to **maximize** the score, Black tries to **minimize** it.

### 2. Alpha-Beta Pruning
An optimization on top of Minimax. It skips branches of the search tree that
can never affect the final decision — making the AI significantly faster without
changing the result.

### 3. Piece-Square Tables (PST)
The AI doesn't just count material — it also scores **piece positions**.
Knights are rewarded for being near the center, kings are rewarded for staying
safe, and pawns are rewarded for advancing toward promotion.

### Difficulty Levels

| Level  | Search Depth | Behavior |
|--------|-------------|----------|
| Easy   | 1 ply | Looks 1 move ahead — good for beginners |
| Medium | 3 ply | Thinks 3 moves ahead — reasonable challenge |
| Hard   | 4 ply | Thinks 4 moves ahead — strong tactical play |

---

## 📁 Project Structure

```
Chess-Master/
│
├── chess_minimax.py    # Complete game — chess engine + UI
└── README.md           # Project documentation
```

---

## 🛠️ Built With

| Tool | Purpose |
|------|---------|
| [Python 3](https://www.python.org/) | Core programming language |
| [Pygame](https://www.pygame.org/) | Graphics, input handling, game loop |
| Minimax Algorithm | AI decision making |
| Alpha-Beta Pruning | AI search optimization |

---

## 📌 Known Limitations

- Pawn promotion always promotes to **Queen** automatically
- No move timer or chess clock
- No save/load game feature
- Hard mode may take a few seconds per move

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

1. Fork the repository
2. Create your feature branch
```bash
git checkout -b feature/your-feature-name
```
3. Commit your changes
```bash
git commit -m "Add your feature"
```
4. Push to the branch
```bash
git push origin feature/your-feature-name
```
5. Open a Pull Request

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 🌟 Show Your Support

If you found this project helpful or interesting, please consider giving it a ⭐ on GitHub — it means a lot!

---

<p align="center">
  Made with ❤️ by <a href="https://www.linkedin.com/in/rimjhimroy2005"><b>Rimjhim Roy</b></a>
</p>
