#!/usr/bin/python3
"""This module contains a class that defines a rectangle."""


class Rectangle:
    """Represent a rectangle."""
    def __init__(self, width=0, height=0):
        """Initialize a new instance of the class

        Args:
            width (int): the rectangle width
            height (int): the rectangle height
        """
        self.width = width
        self.height = height

    def __str__(self):
        """Returns the class string representation.

        Returns:
            str: the string representation
        """
        rectangle_str = ""
        if self.height == 0 or self.width == 0:
            return rectangle_str
        for i in range(self.height):
            rectangle_str += "#" * self.width
            if i < self.height - 1:
                rectangle_str += "\n"
        return rectangle_str

    def __repr__(self):
        """Returns the class representation

        Return:
            str: representation
        """
        return f"Rectangle({self.width}, {self.height})"

    @property
    def width(self):
        """Get or set the width of the rectangle."""
        return self.__width

    @width.setter
    def width(self, value):
        if not isinstance(value, int):
            raise TypeError("width must be an integer")
        if value < 0:
            raise ValueError("width must be >= 0")
        self.__width = value

    @property
    def height(self):
        """Get or set the height of the rectangle."""
        return self.__height

    @height.setter
    def height(self, value):
        if not isinstance(value, int):
            raise TypeError("height must be an integer")
        if value < 0:
            raise ValueError("height must be >= 0")
        self.__height = value

    def area(self):
        """Calculate the area of the rectangle.

        Returns:
            int: area of the rectangle
        """
        return self.height * self.width

    def perimeter(self):
        """Calculate the perimeter of the rectangle.

        Returns:
            int: perimeter of the rectangle
        """
        if self.width == 0 or self.height == 0:
            return 0
        return (self.width * 2) + (self.height * 2)
