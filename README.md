# Basta Fazoolin' - Restaurant Management System

## Project Overview

This project demonstrates object-oriented programming skills through the development of a comprehensive restaurant management system for **Basta Fazoolin' with My Heart**, a family-style Italian restaurant chain. The system manages menus, franchises, and business operations using Python classes.

## My Role: Machine Learning/AI Engineer

As the **Lead Programmer** for Basta Fazoolin', I was responsible for:

- **System Architecture**: Designed and implemented a scalable class-based architecture to organize restaurant data and operations
- **Menu Management**: Created a `Menu` class to handle multiple menu types (brunch, early-bird, dinner, kids) with time-based availability
- **Franchise Operations**: Developed a `Franchise` class to manage multiple restaurant locations with dynamic menu availability
- **Business Structure**: Built a `Business` class to organize the restaurant chain and support future diversification (e.g., "Take a' Arepa" venture)
- **Code Organization**: Structured the codebase into modular components for maintainability and future feature development

## Technologies Used

- **Python 3**: Object-oriented programming with classes, methods, and string representation
- **GitHub**: Version control and project portfolio

## Project Structure

```
basta-fazoolin/
├── README.md           # Project documentation
├── menu.py             # Menu class and menu instances
├── franchise.py        # Franchise class and franchise instances
├── business.py         # Business class and business instances
└── main.py             # Entry point with test cases
```

## Features

### Menu Class
- Stores menu name, items (dictionary), and operating hours
- String representation showing menu name and availability
- `calculate_bill()` method to compute total price for purchased items

### Franchise Class
- Manages restaurant address and available menus
- String representation showing franchise address
- `available_menus()` method to filter menus by time

### Business Class
- Organizes multiple franchises under a business name
- Supports expansion into new restaurant concepts

## Usage

Run the main script to see the system in action:

```bash
python main.py
```

This will display:
- Menu information and availability
- Bill calculations for sample orders
- Available menus at different times for each franchise

## Example Output

```
Brunch menu available from 11 to 16
13.5
21.5
[Brunch menu, Kids menu]
[Brunch menu, Dinner menu, Kids menu, Early-bird dinners menu]
```

## Learning Objectives

This project demonstrates:
- Object-oriented design principles
- Class inheritance and composition
- Time-based business logic
- Scalable architecture for multi-location businesses
- Clean code organization and modularity

## Repository

🔗 [GitHub Repository](https://github.com/ErickStele/basta-fazoolin)

## License

This project is open source and available for educational purposes.
