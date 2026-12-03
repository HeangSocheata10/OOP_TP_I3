class Rectangle:
    def __init__(self, length, width):
        self.set_length(length)
        self.set_width(width)

    # Getter methods
    def get_length(self):
        return self.__length

    def get_width(self):
        return self.__width

    # Setter methods
    def set_length(self, length):
        if length <= 0:
            raise ValueError("Length must be positive.")

        self.__length = length

    def set_width(self, width):
        if width <= 0:
            raise ValueError("Width must be positive.")

        self.__width = width

    # Calculate area
    def area(self):
        return self.__length * self.__width

    # Calculate perimeter
    def perimeter(self):
        return 2 * (self.__length + self.__width)

    # Display information
    def __str__(self):
        return (
            f"Length: {self.__length}\n"
            f"Width: {self.__width}\n"
            f"Area: {self.area()}\n"
            f"Perimeter: {self.perimeter()}"
        )


rect1 = Rectangle(80, 5)

print(rect1)