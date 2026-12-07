from __future__ import annotations

import math
import random

__all__ = ["Level"]


class Level:

    ROCK = "rock"
    ISLAND = "island"

    def __init__(
        self,
        seed,
        width=2400,
        height=720,
        *,
        rock_spawn_rate=0.14,
        island_spawn_rate=0.04,
        cell_size=90,
        edge_margin=80,
        safe_clearance=110,
        corridor_clearance=70,
        corridor_amplitude=70,
        corridor_bump=120,
        corridor_waves=2,
        min_obstacle_gap=30,
        rock_radius=(12, 26),
        island_radius=(38, 66),
        boat_radius=18,
        lighthouse_radius=32,
        destination_radius=30,
        light_radius=240,
    ):
        if width <= 0 or height <= 0:
            raise ValueError("width and height must be positive")
        if edge_margin < 0:
            raise ValueError("edge_margin must not be negative")
        if width < 4 * edge_margin or height < 2 * edge_margin:
            raise ValueError("world is too small for the requested edge_margin")
        if cell_size <= 0:
            raise ValueError("cell_size must be positive")
        if min(boat_radius, lighthouse_radius, destination_radius) <= 0:
            raise ValueError("landmark radii must be positive")
        if light_radius < 0:
            raise ValueError("light_radius must not be negative")
        if min_obstacle_gap < 0:
            raise ValueError("min_obstacle_gap must not be negative")
        if safe_clearance < 0 or corridor_clearance < 0:
            raise ValueError("clearances must not be negative")
        if corridor_amplitude < 0 or corridor_bump < 0:
            raise ValueError("corridor offsets must not be negative")
        if corridor_waves < 0:
            raise ValueError("corridor_waves must not be negative")
        self._check_rate("rock_spawn_rate", rock_spawn_rate)
        self._check_rate("island_spawn_rate", island_spawn_rate)
        if rock_spawn_rate + island_spawn_rate > 1.0:
            raise ValueError(
                "rock_spawn_rate and island_spawn_rate must not exceed 1 together"
            )

        self.seed = self._normalise_seed(seed)
        self.width = int(width)
        self.height = int(height)
        self.rock_spawn_rate = float(rock_spawn_rate)
        self.island_spawn_rate = float(island_spawn_rate)
        self.cell_size = int(cell_size)
        self.edge_margin = int(edge_margin)
        self.safe_clearance = float(safe_clearance)
        self.corridor_clearance = float(corridor_clearance)
        self.corridor_amplitude = float(corridor_amplitude)
        self.corridor_bump = float(corridor_bump)
        self.corridor_waves = int(corridor_waves)
        self.min_obstacle_gap = float(min_obstacle_gap)
        self.rock_radius = self._radius_range("rock_radius", rock_radius)
        self.island_radius = self._radius_range("island_radius", island_radius)
        self.boat_radius = float(boat_radius)
        self.lighthouse_radius = float(lighthouse_radius)
        self.destination_radius = float(destination_radius)
        self.light_radius = float(light_radius)

        self.generate()


    def generate(self):
        self._rng = random.Random(self.seed)
        self._build_anchors()
        self.corridor = self._build_corridor()
        self.obstacles = []
        self._scatter_obstacles()
        self.obstacles.sort(key=lambda obstacle: (obstacle["x"], obstacle["y"]))
        self.rocks = [item for item in self.obstacles if item["kind"] == self.ROCK]
        self.islands = [
            item for item in self.obstacles if item["kind"] == self.ISLAND
        ]
        return self

    def regenerate(self, seed=None):
        self.seed = self._normalise_seed(seed)
        return self.generate()

    def to_dict(self):
        return {
            "seed": self.seed,
            "width": self.width,
            "height": self.height,
            "spawn_rates": {
                "rock": self.rock_spawn_rate,
                "island": self.island_spawn_rate,
            },
            "boat": dict(self.boat),
            "lighthouse": dict(self.lighthouse),
            "destination": dict(self.destination),
            "corridor": list(self.corridor),
            "obstacles": [dict(item) for item in self.obstacles],
        }

    def summary(self):
        return {
            "seed": self.seed,
            "rocks": len(self.rocks),
            "islands": len(self.islands),
            "obstacles": len(self.obstacles),
        }



    def _build_anchors(self):
        middle_y = self.height / 2
        self.boat = {
            "type": "boat",
            "x": float(self.edge_margin),
            "y": float(middle_y),
            "radius": self.boat_radius,
        }
        self.lighthouse = {
            "type": "lighthouse",
            "x": float(self.width / 2),
            "y": float(middle_y),
            "radius": self.lighthouse_radius,
            "light_radius": self.light_radius,
        }
        self.destination = {
            "type": "destination",
            "x": float(self.width - self.edge_margin),
            "y": float(middle_y),
            "radius": self.destination_radius,
        }

    def _build_corridor(self):
        steps = max(12, int(self.width / 100))
        top = float(self.edge_margin)
        bottom = float(self.height - self.edge_margin)
        start = self.boat
        end = self.destination
        points = []
        for index in range(steps + 1):
            t = index / steps
            x = self._lerp(start["x"], end["x"], t)
            y = self._lerp(start["y"], end["y"], t)
            y += self.corridor_amplitude * math.sin(
                math.tau * self.corridor_waves * t
            )
            y += self.corridor_bump * math.sin(math.pi * t)
            points.append((x, min(max(y, top), bottom)))
        return points

    def _scatter_obstacles(self):
        rng = self._rng
        cell = float(self.cell_size)
        columns = max(1, int((self.width - 2 * self.edge_margin) // cell))
        rows = max(1, int((self.height - 2 * self.edge_margin) // cell))
        grid_width = columns * cell
        grid_height = rows * cell
        offset_x = (self.width - grid_width) / 2
        offset_y = (self.height - grid_height) / 2

        for row in range(rows):
            for column in range(columns):
                roll = rng.random()
                if roll < self.island_spawn_rate:
                    kind = self.ISLAND
                    radius = rng.uniform(*self.island_radius)
                elif roll < self.island_spawn_rate + self.rock_spawn_rate:
                    kind = self.ROCK
                    radius = rng.uniform(*self.rock_radius)
                else:
                    continue

                x = offset_x + (column + 0.5) * cell
                y = offset_y + (row + 0.5) * cell
                x += rng.uniform(-0.35, 0.35) * cell
                y += rng.uniform(-0.35, 0.35) * cell

                if self._can_place(x, y, radius):
                    self.obstacles.append(
                        {"kind": kind, "x": x, "y": y, "radius": radius}
                    )

    def _can_place(self, x, y, radius):
        if not (radius <= x <= self.width - radius):
            return False
        if not (radius <= y <= self.height - radius):
            return False

        for anchor in (self.boat, self.lighthouse, self.destination):
            clearance = self.safe_clearance + anchor["radius"] + radius
            if math.hypot(x - anchor["x"], y - anchor["y"]) < clearance:
                return False

        if self._distance_to_corridor(x, y) < self.corridor_clearance + radius:
            return False

        for other in self.obstacles:
            clearance = radius + other["radius"] + self.min_obstacle_gap
            if math.hypot(x - other["x"], y - other["y"]) < clearance:
                return False

        return True

    def _distance_to_corridor(self, x, y):
        points = self.corridor
        best = math.inf
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            distance = self._point_segment_distance(x, y, x1, y1, x2, y2)
            if distance < best:
                best = distance
        return best

    @staticmethod
    def _point_segment_distance(px, py, x1, y1, x2, y2):
        dx = x2 - x1
        dy = y2 - y1
        if dx == 0 and dy == 0:
            return math.hypot(px - x1, py - y1)
        t = ((px - x1) * dx + (py - y1) * dy) / (dx * dx + dy * dy)
        t = min(1.0, max(0.0, t))
        closest_x = x1 + t * dx
        closest_y = y1 + t * dy
        return math.hypot(px - closest_x, py - closest_y)

    @staticmethod
    def _lerp(start, end, t):
        return start + (end - start) * t

    @staticmethod
    def _normalise_seed(seed):
        if seed is None:
            return random.SystemRandom().randrange(2**32)
        if not isinstance(seed, (int, str, bytes, bytearray)):
            raise TypeError("seed must be an int, str, bytes or None")
        return seed

    @staticmethod
    def _check_rate(name, value):
        if not 0.0 <= value <= 1.0:
            raise ValueError(f"{name} must be between 0 and 1")

    @staticmethod
    def _radius_range(name, value):
        try:
            low, high = value
        except (TypeError, ValueError):
            raise ValueError(f"{name} must be a (min, max) pair") from None
        if low <= 0 or high < low:
            raise ValueError(f"{name} must contain positive, ordered values")
        return (float(low), float(high))


if __name__ == "__main__":
    level = Level(seed="lead-the-light")
    print(level)
    print("boat       :", level.boat)
    print("lighthouse :", level.lighthouse)
    print("destination:", level.destination)
    print(
        "spawn rates: rock=%.2f island=%.2f"
        % (level.rock_spawn_rate, level.island_spawn_rate)
    )
    for obstacle in level.obstacles[:8]:
        print(
            "  %-6s x=%7.1f y=%6.1f r=%4.1f"
            % (
                obstacle["kind"],
                obstacle["x"],
                obstacle["y"],
                obstacle["radius"],
            )
        )

    assert level.to_dict() == Level(seed="lead-the-light").to_dict()
    print("same seed -> same level: yes")
