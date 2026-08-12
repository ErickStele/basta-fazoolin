"""
Basta Fazoolin' - Restaurant Management System
Main Entry Point

This script demonstrates the complete restaurant management system,
including menu operations, franchise management, and business organization.

Usage:
    python main.py

Author: ErickStele
Role: Machine Learning/AI Engineer
"""

from menu import brunch, early_bird, dinner, kids
from franchise import flagship_store, new_installment
from business import basta_fazoolin, arepa_business


if __name__ == "__main__":
    print("=" * 50)
    print("Basta Fazoolin' with My Heart - Menu System")
    print("=" * 50)
    
    # Display all menus
    print("\n--- Available Menus ---")
    for menu in [brunch, early_bird, dinner, kids]:
        print(menu)
    
    # Calculate bills
    print("\n--- Sample Orders ---")
    brunch_order = ["pancakes", "home fries", "coffee"]
    print(f"Brunch order {brunch_order}: ${brunch.calculate_bill(brunch_order)}")
    
    earlybird_order = ["salumeria plate", "mushroom ravioli (vegan)"]
    print(f"Early-bird order {earlybird_order}: ${early_bird.calculate_bill(earlybird_order)}")
    
    # Franchise operations
    print("\n--- Franchise Locations ---")
    print(f"Flagship store: {flagship_store}")
    print(f"New installment: {new_installment}")
    
    print("\n--- Menus by Time ---")
    print(f"Menus available at 12:00: {[m.name for m in flagship_store.available_menus(12)]}")
    print(f"Menus available at 17:00: {[m.name for m in flagship_store.available_menus(17)]}")
    
    # Business overview
    print("\n--- Business Overview ---")
    print(f"Business: {basta_fazoolin.name}")
    print(f"Franchises: {len(basta_fazoolin.franchises)}")
    
    print(f"\nExpansion: {arepa_business.name}")
    print(f"Location: {arepa_business.franchises[0].address}")
    
    print("\n" + "=" * 50)
    print("System demonstration complete!")
    print("=" * 50)
