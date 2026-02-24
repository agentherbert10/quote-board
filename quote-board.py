#!/usr/bin/env python3
"""
Quote Board - Personal quote management
"""

import json
import random
import sys
from datetime import datetime
from pathlib import Path

QUOTES_FILE = Path(__file__).parent / "quotes.json"

def load_quotes():
    """Load quotes from JSON file"""
    if QUOTES_FILE.exists():
        with open(QUOTES_FILE, 'r') as f:
            return json.load(f)
    return []

def save_quotes(quotes):
    """Save quotes to JSON file"""
    with open(QUOTES_FILE, 'w') as f:
        json.dump(quotes, f, indent=2)

def add_quote(text, category="general", source="unknown"):
    """Add a new quote"""
    quotes = load_quotes()
    new_quote = {
        "id": max([q.get("id", 0) for q in quotes] + [0]) + 1,
        "text": text,
        "category": category,
        "source": source,
        "dateAdded": datetime.now().strftime("%Y-%m-%d"),
        "starred": False
    }
    quotes.append(new_quote)
    save_quotes(quotes)
    return new_quote

def get_random_quote(category=None):
    """Get a random quote, optionally filtered by category"""
    quotes = load_quotes()
    if category:
        quotes = [q for q in quotes if q.get("category") == category]
    
    if not quotes:
        return None
    return random.choice(quotes)

def list_quotes(category=None, starred_only=False):
    """List all quotes, optionally filtered"""
    quotes = load_quotes()
    
    if category:
        quotes = [q for q in quotes if q.get("category") == category]
    if starred_only:
        quotes = [q for q in quotes if q.get("starred")]
    
    return quotes

def star_quote(quote_id):
    """Mark a quote as starred"""
    quotes = load_quotes()
    for q in quotes:
        if q["id"] == quote_id:
            q["starred"] = True
            save_quotes(quotes)
            return q
    return None

def format_quote(quote):
    """Format a quote for display/texting"""
    text = f'"{quote["text"]}"'
    if quote.get("source") != "unknown":
        text += f"\n— {quote['source']}"
    return text

# CLI
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: quote-board.py [add|random|list|star] [args...]")
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "add":
        text = sys.argv[2] if len(sys.argv) > 2 else input("Quote text: ")
        category = sys.argv[3] if len(sys.argv) > 3 else "general"
        source = sys.argv[4] if len(sys.argv) > 4 else "unknown"
        quote = add_quote(text, category, source)
        print(f"Added quote #{quote['id']}")
    
    elif command == "random":
        category = sys.argv[2] if len(sys.argv) > 2 else None
        quote = get_random_quote(category)
        if quote:
            print(format_quote(quote))
        else:
            print("No quotes found")
    
    elif command == "list":
        category = sys.argv[2] if len(sys.argv) > 2 else None
        quotes = list_quotes(category)
        for q in quotes:
            print(f"[{q['id']}] {format_quote(q)}")
    
    elif command == "star":
        quote_id = int(sys.argv[2])
        quote = star_quote(quote_id)
        if quote:
            print(f"Starred: {format_quote(quote)}")
        else:
            print("Quote not found")
