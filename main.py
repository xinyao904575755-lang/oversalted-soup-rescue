#!/usr/bin/env python3
"""Save the Oversalted Soup — writes one rescue plan to /output/entry.txt.

Original plan, written for this competition. A full pot of oversalted
vegetable soup, guests in 20 minutes, ordinary kitchen staples only.
"""
import os

PLAN = """Save the soup in 20 minutes.
1. Stop adding salt and turn the heat to medium.
2. Add 500 ml unsalted water or unsalted stock, tasting as you go.
3. Stir in 2 peeled, quartered potatoes and 100 g dry rice or small pasta. Simmer 12 minutes until tender.
4. Squeeze in half a lemon and add 1 teaspoon of sugar. Taste; add a little more lemon if it still tastes sharp.
5. Serve with plain bread or unsalted rice on the side.
Why it works: the extra unsalted liquid and bulk spread the salt thinner — dilution does the real work — while lemon and a touch of sugar make the saltiness taste milder."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)

if __name__ == "__main__":
    main()
