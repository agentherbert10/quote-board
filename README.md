# Quote Board

Personal quote collection. Add quotes as you encounter them, retrieve random ones anytime, search by category.

## Usage

### Add a quote
```bash
python3 quote-board.py add "Quote text here" category source
```

Examples:
```bash
python3 quote-board.py add "Kindness at home is the real measure of character" character unknown
python3 quote-board.py add "Build small, test as you go" work "Herbert's playbook"
```

### Get a random quote
```bash
python3 quote-board.py random [category]
```

Examples:
```bash
python3 quote-board.py random          # Any random quote
python3 quote-board.py random work     # Random quote from 'work' category
```

### List all quotes
```bash
python3 quote-board.py list [category]
```

Examples:
```bash
python3 quote-board.py list            # All quotes
python3 quote-board.py list character  # All quotes in 'character' category
```

### Star a quote
```bash
python3 quote-board.py star <id>
```

## Format

Quotes stored as JSON with:
- `id` — unique identifier
- `text` — the quote itself
- `category` — optional category (e.g., character, work, life, philosophy)
- `source` — who said it (or "unknown")
- `dateAdded` — when it was added
- `starred` — whether you've marked it as favorite

## Categories (suggestions)
- `character` — about personality, integrity, who you are
- `work` — about building, craft, execution
- `life` — about living, priorities, meaning
- `people` — about relationships, communication
- `philosophy` — broader wisdom

Feel free to create your own.

## Future
- Cron job to text you random quotes daily/weekly
- Integration with iMessage for easy access
