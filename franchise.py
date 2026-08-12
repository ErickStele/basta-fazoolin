"""
Franchise Module for Basta Fazoolin' Restaurant Management System.

This module defines the Franchise class and creates franchise instances
for different restaurant locations. Each franchise has an address and
a list of available menus.

Classes:
    Franchise: Represents a restaurant location with address and menus.

Author: ErickStele
Role: Machine Learning/AI Engineer
"""

from menu import brunch, dinner, kids, early_bird


class Franchise:
    """
    A class representing a restaurant franchise location.
    
    Attributes:
        address (str): Physical address of the franchise.
        menus (list): List of Menu objects available at this location.
    
    Methods:
        __repr__: Returns string representation (address) of the franchise.
        available_menus: Returns menus available at a given time.
    """
    
    def __init__(self, address, menus):
        """
        Initialize a Franchise instance.
        
        Args:
            address (str): Physical address of the restaurant.
            menus (list): List of Menu objects available at this location.
        """
        self.address = address
        self.menus = menus
    
    def __repr__(self):
        """
        Return string representation of the franchise.
        
        Returns:
            str: The franchise address.
        """
        return self.address
    
    def available_menus(self, time):
        """
        Return list of menus available at the given time.
        
        Args:
            time (int): Hour in 24-hour format to check availability.
        
        Returns:
            list: List of Menu objects that are open at the specified time.
        
        Note:
            A menu is considered available if time is within [start_time, end_time].
        """
        available = []
        for menu in self.menus:
            if menu.start_time <= time <= menu.end_time:
                available.append(menu)
        return available


# Franchise instances for Basta Fazoolin' restaurant chain
all_menus = [brunch, dinner, kids, early_bird]
flagship_store = Franchise("1232 West End Road", all_menus)
new_installment = Franchise("12 East Mulberry Street", all_menus)


if __name__ == "__main__":
    # Test Franchise class functionality
    print(f"Menus available at 12:00: {flagship_store.available_menus(12)}")
    print(f"Menus available at 17:00: {flagship_store.available_menus(17)}")
