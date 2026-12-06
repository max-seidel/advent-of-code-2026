from __future__ import annotations
from dataclasses import dataclass
import math


@dataclass(slots=True)
class Vector2:
    x: float = 0.0
    y: float = 0.0

    ZERO = None  # Populated below
    ONE = None
    UP = None
    DOWN = None
    LEFT = None
    RIGHT = None

    def __add__(self, other: Vector2) -> Vector2:
        return Vector2(self.x + other.x, self.y + other.y)

    def __sub__(self, other: Vector2) -> Vector2:
        return Vector2(self.x - other.x, self.y - other.y)

    def __mul__(self, scalar: float | Vector2) -> Vector2:
        if isinstance(scalar, Vector2):
            return Vector2(self.x * scalar.x, self.y * scalar.y)
        return Vector2(self.x * scalar, self.y * scalar)

    def __rmul__(self, scalar: float) -> Vector2:
        return Vector2(self.x * scalar, self.y * scalar)

    def __truediv__(self, scalar: float | Vector2) -> Vector2:
        if isinstance(scalar, Vector2):
            return Vector2(self.x / scalar.x, self.y / scalar.y)
        return Vector2(self.x / scalar, self.y / scalar)

    def __neg__(self) -> Vector2:
        return Vector2(-self.x, -self.y)

    def __iter__(self):
        yield self.x
        yield self.y

    def length(self) -> float:
        return math.hypot(self.x, self.y)

    def length_squared(self) -> float:
        return self.x * self.x + self.y * self.y

    def normalized(self) -> Vector2:
        l = self.length()
        return Vector2(self.x / l, self.y / l) if l > 0.0 else Vector2(0.0, 0.0)

    def distance_to(self, to: Vector2) -> float:
        return math.hypot(to.x - self.x, to.y - self.y)

    def distance_squared_to(self, to: Vector2) -> float:
        dx, dy = to.x - self.x, to.y - self.y
        return dx * dx + dy * dy

    def dot(self, with_vec: Vector2) -> float:
        return self.x * with_vec.x + self.y * with_vec.y

    def cross(self, with_vec: Vector2) -> float:
        return self.x * with_vec.y - self.y * with_vec.x

    def angle(self) -> float:
        return math.atan2(self.y, self.x)

    def angle_to(self, to: Vector2) -> float:
        return math.atan2(self.cross(to), self.dot(to))

    def rotated(self, angle_rad: float) -> Vector2:
        cos_a, sin_a = math.cos(angle_rad), math.sin(angle_rad)
        return Vector2(
            self.x * cos_a - self.y * sin_a,
            self.x * sin_a + self.y * cos_a,
        )
    
    def rotated_90(self, clockwise: bool = True) -> Vector2:
        return Vector2(self.y, -self.x) if clockwise else Vector2(-self.y, self.x)

    def lerp(self, to: Vector2, weight: float) -> Vector2:
        return Vector2(
            self.x + (to.x - self.x) * weight,
            self.y + (to.y - self.y) * weight,
        )

    def move_toward(self, to: Vector2, delta: float) -> Vector2:
        diff = to - self
        dist = diff.length()
        if dist <= delta or dist == 0.0:
            return Vector2(to.x, to.y)
        return self + (diff / dist) * delta

    def slide(self, normal: Vector2) -> Vector2:
        return self - normal * self.dot(normal)

    def reflect(self, normal: Vector2) -> Vector2:
        return 2.0 * normal * self.dot(normal) - self
    
    def __hash__(self):
        return hash(self.x) + self.y

    @classmethod
    def from_angle(cls, angle_rad: float) -> Vector2:
        return cls(math.cos(angle_rad), math.sin(angle_rad))


Vector2.ZERO = Vector2(0.0, 0.0)
Vector2.ONE = Vector2(1.0, 1.0)
Vector2.UP = Vector2(0.0, -1.0)
Vector2.DOWN = Vector2(0.0, 1.0)
Vector2.LEFT = Vector2(-1.0, 0.0)
Vector2.RIGHT = Vector2(1.0, 0.0)