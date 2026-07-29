# Polygon Area Calculator - freeCodeCamp Python Project

**Implements object-oriented programming to build calculator for Rectangle class and its Square subclass**

## Overview

A Python application that demonstrates object-oriented programming (OOP) by implementing a `Rectangle` class and a `Square` subclass. The project performs geometric calculations while showcasing inheritance, method overriding, and class relationships.

## Features

### Rectangle Class

- Create rectangles with customizable width and height.
- Update dimensions using setter methods.
- Calculate area, perimeter, and diagonal length.
- Generate a visual representation of the rectangle using `*` characters.
- Determine how many smaller rectangles or squares can fit inside a rectangle.

### Square Class

- Create squares using a single side length.
- Inherit all functionality from the `Rectangle` class.
- Override dimension setters to maintain equal width and height.
- Update both dimensions simultaneously using a dedicated `set_side` method.

## Output Format

- Display `Rectangle(width=<width>, height=<height>)` when printing a rectangle.
- Display `Square(side=<side>)` when printing a square.
- Return a text-based picture of the shape using `*` characters.
- Return `Too big for picture.` when either dimension exceeds 50.

### Example Output

```
Rectangle(width=10, height=3)
**********
**********
**********
```
