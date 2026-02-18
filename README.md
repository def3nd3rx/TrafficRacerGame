# 🏎️ Traffic Racer

A 2D arcade racing game built with Python and **Pygame**. The player controls a car, dodging traffic moving in both the same and opposite directions.

## 🎮 About the Game

Traffic Racer is a classic arcade game in the "endless racer" genre. The player chooses one of six cars and drives down the road, earning points for every frame of survival. Traffic moves realistically: cars in the same direction are slower, oncoming traffic is faster, and NPC vehicles avoid colliding with each other thanks to a dynamic braking system.

**Key Features:**

- Four-lane road with realistic two-way traffic
- 6 playable cars to choose from (Mercedes, Ferrari, Formula 1, Lamborghini, Police, Corvette)
- Health system (HP) — 3 lives before Game Over
- Intelligent traffic with an NPC collision avoidance system
- Main menu, car selection screen, and Game Over screen
- Sound effects (engine, crash)
- Infinite road scrolling

## 🛠️ Technologies

| Technology | Purpose |
|---|---|
| Python 3.12.4 | Programming language |
| Pygame 2.6.1 | Game framework (graphics, sound, input) |
| OOP | Project architecture (MyCar, Road, TrafficCar classes) |

## 📁 Project Structure

```
traffic_racer/
├── main.py              # Main game file (game loop, states, spawning)
├── my_car.py            # Player car class (movement, hitbox, collisions)
├── road.py              # Road surface class (sprite, scrolling)
├── traffic.py           # Traffic car class (movement, direction, braking)
├── images/              # Car and road images
│   ├── mercedes.png
│   ├── ferrafi.png
│   ├── formula1.png
│   ├── lamborgini.png
│   ├── police_car.png
│   ├── corvette.png
│   ├── road.png
│   ├── traffic_car1.png
│   ├── traffic_car2.png
│   ├── traffic_car3.png
│   ├── traffic_car4.png
│   └── traffic_car5.png
└── sounds/              # Sound effects
    ├── engine.wav
    └── crash.wav
```

## 🚀 Installation & Running

**1. Clone the repository:**
```bash
git clone https://github.com/def3nd3rx/traffic-racer.git
cd traffic-racer
```

**2. Install dependencies:**
```bash
pip install pygame
```

**3. Run the game:**
```bash
python main.py
```

## 🕹️ Controls

| Key | Action |
|---|---|
| `W` / `↑` | Move forward |
| `S` / `↓` | Move backward |
| `A` / `←` | Move left |
| `D` / `→` | Move right |
| `Enter` | Confirm selection / Start game |
| `ESC` | Return to menu |
| `R` | Restart (on Game Over screen) |
| `Q` | Quit game (from main menu) |

## 🧩 Architecture

The project is built using **object-oriented programming** principles:

- **`TrafficCar`** (extends `pygame.sprite.Sprite`) — NPC car class. Supports two movement directions and a braking system: each car checks whether there is another car ahead in the same lane and reduces its speed to avoid collisions.
- **`Road`** (extends `pygame.sprite.Sprite`) — background road class with infinite vertical scrolling.

The game loop in `main.py` implements a **state machine** with four states: `menu` → `select_car` → `game` → `game_over`.

## 📄 License

