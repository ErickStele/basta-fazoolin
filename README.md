# 🍝 Basta Fazoolin' - Restaurant Management System

> **Object-Oriented Python Project | Machine Learning/AI Engineering Portfolio**

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Complete-brightgreen.svg)]()

A comprehensive restaurant management system built with object-oriented Python for **Basta Fazoolin' with My Heart**, a family-style Italian restaurant chain. This project demonstrates scalable architecture for multi-location business operations with time-based menu management.

---

## 👨‍💻 My Role: Machine Learning/AI Engineer

As the **Lead Programmer** hired to organize the restaurant's growing operations, I was responsible for:

| Responsibility | Description |
|----------------|-------------|
| **System Architecture** | Designed and implemented a scalable class-based architecture to organize restaurant data and operations |
| **Menu Management** | Created a `Menu` class to handle multiple menu types (brunch, early-bird, dinner, kids) with time-based availability |
| **Franchise Operations** | Developed a `Franchise` class to manage multiple restaurant locations with dynamic menu availability |
| **Business Structure** | Built a `Business` class to organize the restaurant chain and support future diversification |
| **Code Organization** | Structured the codebase into modular, maintainable components following OOP best practices |

---

## 🚀 Features

### Menu System
- ✅ Multiple menu types with distinct operating hours (24-hour time format)
- ✅ Automatic bill calculation for customer orders
- ✅ String representation for menu display
- ✅ Time-based availability checking

### Franchise Management
- ✅ Multi-location support with unique addresses
- ✅ Dynamic menu availability based on time of day
- ✅ Centralized menu management across locations

### Business Organization
- ✅ Hierarchical structure (Business → Franchise → Menu)
- ✅ Support for business diversification (e.g., "Take a' Arepa" expansion)
- ✅ Scalable architecture for future growth

---

## 🛠️ Tech Stack

- **Language**: Python 3.x
- **Paradigm**: Object-Oriented Programming (OOP)
- **Key Concepts**: Classes, inheritance, composition, magic methods (`__repr__`, `__init__`)
- **Version Control**: Git & GitHub
- **Project Structure**: Modular design with separation of concerns

---

## 📁 Project Structure

```
basta-fazoolin/
├── README.md           # Project documentation (this file)
├── LICENSE             # MIT License
├── requirements.txt    # Project dependencies
├── menu.py             # Menu class + menu instances (brunch, early_bird, dinner, kids)
├── franchise.py        # Franchise class + franchise instances (flagship_store, new_installment)
├── business.py         # Business class + business instances (basta_fazoolin, arepa_business)
└── main.py             # Entry point with complete system demonstration
```

---

## 📦 Installation

### Prerequisites
- Python 3.6 or higher
- Git (optional, for cloning)

### Setup

```bash
# Clone the repository
git clone https://github.com/ErickStele/basta-fazoolin.git
cd basta-fazoolin

# Install dependencies (optional - uses only standard library)
pip install -r requirements.txt
```

---

## ▶️ Usage

### Run the Complete System

```bash
python main.py
```

### Expected Output

```
==================================================
Basta Fazoolin' with My Heart - Menu System
==================================================

--- Available Menus ---
Brunch menu available from 11 to 16
Early-bird dinners menu available from 15 to 18
Dinner menu available from 17 to 23
kidsˊ menu available from 11 to 21

--- Sample Orders ---
Brunch order ['pancakes', 'home fries', 'coffee']: $13.5
Early-bird order ['salumeria plate', 'mushroom ravioli (vegan)']: $21.5

--- Franchise Locations ---
Flagship store: 1232 West End Road
New installment: 12 East Mulberry Street

--- Menus by Time ---
Menus available at 12:00: ['Brunch', 'kidsˊ menu']
Menus available at 17:00: ['Brunch', 'Dinner', 'kidsˊ menu', 'Early-bird dinners']

--- Business Overview ---
Business: Basta Fazoolinˊ with My Heart
Franchises: 2

Expansion: Take aˊ Arepa
Location: 189 Fitzgerald Avenue

==================================================
System demonstration complete!
==================================================
```

### Individual Module Testing

```bash
# Test Menu class
python menu.py

# Test Franchise class
python franchise.py

# Test Business class
python business.py
```

---

## 📚 Class Documentation

### `Menu` Class

**Purpose**: Represents a restaurant menu with items, pricing, and operating hours.

**Attributes**:
- `name` (str): Menu name (e.g., "Brunch", "Dinner")
- `items` (dict): Dictionary mapping item names to prices
- `start_time` (int): Opening hour in 24-hour format
- `end_time` (int): Closing hour in 24-hour format

**Methods**:
- `__repr__()`: Returns string representation with name and availability
- `calculate_bill(purchased_items)`: Calculates total price for a list of items

### `Franchise` Class

**Purpose**: Represents a single restaurant location with its available menus.

**Attributes**:
- `address` (str): Physical location of the franchise
- `menus` (list): List of Menu objects available at this location

**Methods**:
- `__repr__()`: Returns the franchise address
- `available_menus(time)`: Returns list of menus available at given hour

### `Business` Class

**Purpose**: Organizes multiple franchises under a single business entity.

**Attributes**:
- `name` (str): Business name
- `franchises` (list): List of Franchise objects

---

## 🎯 Learning Objectives Demonstrated

This project showcases proficiency in:

1. **Object-Oriented Design**: Clean class structure with clear responsibilities
2. **Encapsulation**: Data and methods bundled within appropriate classes
3. **Composition**: Business contains Franchises, Franchises contain Menus
4. **Time-Based Logic**: Filtering menus by operating hours
5. **Scalable Architecture**: Easy to add new menus, locations, or businesses
6. **Code Organization**: Modular file structure following Python best practices
7. **Documentation**: Comprehensive docstrings and README

---

## 📖 Attribution

This project was developed as part of the **Codecademy "Basta Fazoolin'" curriculum** for learning object-oriented programming in Python. While the project structure and requirements follow the educational material, the implementation includes:

- Original code organization and modular structure
- Comprehensive documentation and docstrings
- Professional README with installation and usage instructions
- MIT License for educational and portfolio purposes

**Purpose**: This repository serves as a **learning portfolio project** demonstrating OOP skills and Python best practices for Machine Learning/AI Engineer positions.

---

## 🔗 Repository

- **GitHub**: [ErickStele/basta-fazoolin](https://github.com/ErickStele/basta-fazoolin)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

## 📧 Contact

For questions or collaboration opportunities, please reach out via GitHub.

---

*Built with ❤️ by ErickStele | Machine Learning/AI Engineer Portfolio*
