class Menu:
  def __init__(self, name, items, start_time, end_time):
    self.name = name
    self.items = items
    self.start_time = start_time
    self.end_time = end_time
  
  def __repr__(self):
    return f"{self.name} menu available from {self.start_time} to {self.end_time}"
  
  def calculate_bill(self, purchased_items):
    """Calculate total price for a list of purchased items."""
    total_price = 0
    for item in purchased_items:
      if item in self.items:
        total_price += self.items[item]
    return total_price


# Menu instances
brunch_items = {
  'pancakes': 7.50, 
  'waffles': 9.00, 
  'burger': 11.00, 
  'home fries': 4.50, 
  'coffee': 1.50, 
  'espresso': 3.00, 
  'tea': 1.00, 
  'mimosa': 10.50, 
  'orange juice': 3.50
}
brunch = Menu("Brunch", brunch_items, 11, 16)

early_bird_items = {
  'salumeria plate': 8.00, 
  'salad and breadsticks (serves 2, no refills)': 14.00, 
  'pizza with quattro formaggi': 9.00, 
  'duck ragu': 17.50, 
  'mushroom ravioli (vegan)': 13.50, 
  'coffee': 1.50, 
  'espresso': 3.00,
}
early_bird = Menu("Early-bird dinners", early_bird_items, 15, 18)

dinner_items = {
  'crostini with eggplant caponata': 13.00, 
  'caesar salad': 16.00, 
  'pizza with quattro formaggi': 11.00, 
  'duck ragu': 19.50, 
  'mushroom ravioli (vegan)': 13.50, 
  'coffee': 2.00, 
  'espresso': 3.00,
}
dinner = Menu("Dinner", dinner_items, 17, 23)

kids_items = {
  'chicken nuggets': 6.50, 
  'fusilli with wild mushrooms': 12.00, 
  'apple juice': 3.00
}
kids = Menu("kids\u00b4 menu", kids_items, 11, 21)


if __name__ == "__main__":
  # Test Menu class
  print(brunch)
  
  brunch_order = ["pancakes", "home fries", "coffee"]
  print(f"Brunch order total: ${brunch.calculate_bill(brunch_order)}")
  
  earlybird_order = ["salumeria plate", "mushroom ravioli (vegan)"]
  print(f"Early-bird order total: ${early_bird.calculate_bill(earlybird_order)}")
