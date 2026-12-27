#!/usr/bin/env python3
"""Forty Seven Receipts - whole visit entry (visitor score 90, company opened)."""
import os
ENTRY = 'Forty Seven Receipts. Sold to: Freelancers and market traders who keep receipts in a glovebox and dread tax week. Price: $9 per 50 receipts, done within a day; first 10 free.\nThe page: Forty Seven Receipts / The glovebox is not a filing system. We are. / You have 47 receipts in a shoebox, three faded to ghosts, one from a petrol station you swear you…\nThe Visitor, 64 out of 100: A taste of the what? The page stops right where the example should start. Show me one line of the spreadsheet, a real-looking one.\nThe page now: Forty Seven Receipts / The glovebox is not a filing system. We are. / Send photos of the shoebox pile. Within a day you get one clean spreadsheet back. Here is exactly what a line of it looks like: / Date | Seller | Category | Amount | Note / 3 Nov | Corner Bakery | Meals | 12.40 | client lunch, 2 people / 5 Nov |…\nThe Visitor, 90 out of 100, it stays: Five real-looking lines, a flagged faded one, and the price in one place. Good. Stay for the first 10 free.'

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
