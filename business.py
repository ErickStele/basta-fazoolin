"""
Business Module for Basta Fazoolin' Restaurant Management System.

This module defines the Business class and creates business instances
for organizing multiple franchises under a single business entity.
Supports business diversification (e.g., "Take a' Arepa" expansion).

Classes:
    Business: Represents a business entity containing multiple franchises.

Author: ErickStele
Role: Machine Learning/AI Engineer
"""

from menu import Menu
from franchise import Franchise, flagship_store, new_installment


class Business:
    """
    A class representing a business entity containing multiple franchises.
    
    Attributes:
        name (str): Name of the business.
        franchises (list): List of Franchise objects owned by this business.
    
    Methods:
        __init__: Initialize business with name and list of franchises.
    """
    
    def __init__(self, name, franchises):
        """
        Initialize a Business instance.
        
        Args:
            name (str): Name of the business.
            franchises (list): List of Franchise objects.
        """
        self.name = name
        self.franchises = franchises


# Business instance for original Italian restaurant chain
basta_fazoolin = Business("Basta Fazoolin\u00b4 with My Heart", [flagship_store, new_installment])

# Take a' Arepa expansion - new business venture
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
    # Test Business class functionality
    print(f"Business: {basta_fazoolin.name}")
    print(f"Number of franchises: {len(basta_fazoolin.franchises)}")
    print(f"\nNew business: {arepa_business.name}")
    print(f"Franchise address: {arepa_business.franchises[0].address}")
