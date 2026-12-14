class Vector2D:

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __add__(self, other):
        return Vector2D(
            self.x + other.x,
            self.y + other.y
        )

    def __sub__(self, other):
        return Vector2D(
            self.x - other.x,
            self.y - other.y
        )

    def __mul__(self, scalar):
        return Vector2D(
            self.x * scalar,
            self.y * scalar
        )


# Create objects
v1 = Vector2D(5, 8)
v2 = Vector2D(7, 8)

print("Vector 1:", v1)
print("Vector 2:", v2)

print("Addition:", v1 + v2)
print("Subtraction:", v1 - v2)
print("Multiplication:", v1 * 2)