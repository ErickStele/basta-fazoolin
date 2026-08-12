from menu import brunch, dinner, kids, early_bird


class Franchise:
  def __init__(self, address, menus):
    self.address = address
    self.menus = menus
  
  def __repr__(self):
    return self.address
  
  def available_menus(self, time):
    """Return list of menus available at the given time."""
    available = []
    for menu in self.menus:
      if time >= menu.start_time and time <= menu.end_time:
        available.append(menu)
    return available


# Franchise instances
all_menus = [brunch, dinner, kids, early_bird]
flagship_store = Franchise("1232 West End Road", all_menus)
new_installment = Franchise("12 East Mulberry Street", all_menus)


if __name__ == "__main__":
  # Test Franchise class
  print(f"Menus available at 12:00: {flagship_store.available_menus(12)}")
  print(f"Menus available at 17:00: {flagship_store.available_menus(17)}")
