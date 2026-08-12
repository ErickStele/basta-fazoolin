from menu import Menu
from franchise import Franchise


class Business:
  def __init__(self, name, franchises):
    self.name = name
    self.franchises = franchises


# Business instances
from franchise import flagship_store, new_installment

basta_fazoolin = Business("Basta Fazoolin\u00b4 with My Heart", [flagship_store, new_installment])

# Take a' Arepa expansion
arepas_items = {
  'arepa pabellon': 7.00, 
  'pernil arepa': 8.50, 
  'guayanes arepa': 8.00, 
  'jamon arepa': 7.50
}
arepas_menu = Menu("Take a\u00b4 Arepa", arepas_items, 10, 20)
arepas_place = Franchise("189 Fitzgerald Avenue", [arepas_menu])
arepa_business = Business("Take a\u00b4 Arepa", [arepas_place])


if __name__ == "__main__":
  # Test Business class
  print(f"Business: {basta_fazoolin.name}")
  print(f"Number of franchises: {len(basta_fazoolin.franchises)}")
  print(f"\nNew business: {arepa_business.name}")
  print(f"Franchise address: {arepa_business.franchises[0].address}")
