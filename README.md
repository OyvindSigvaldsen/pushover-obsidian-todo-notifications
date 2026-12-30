# Pushover notifications for Obsidian to-dos

A small Python script that looks through the Markdown files in an Obsidian vault every day at 06:00 and sends a [Pushover](https://pushover.net) notification for each unfinished to-do that is overdue, due today or due tomorrow.

## To-do format

```markdown
- [ ] #work Send the report [due:: 2025-01-15]
```

- The to-do must be unticked, have a tag before the text, and end with the due date as `YYYY-MM-DD`.
- A to-do with a due date but no tag stops the script with an error.
- The notification title is the tag and when the to-do is due, in Norwegian. To change the language, edit `locale='nb'` in `notifications.py`.

## Set up

Needs Python 3.12 or newer, a Pushover account and a Pushover application, which gives you an API token.

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env
```

Fill in `.env`:

| Variable | Value |
|---|---|
| `PUSHOVER_API_TOKEN` | Your application's API token |
| `PUSHOVER_USER_TOKEN` | Your user key |

Git ignores `.env`, so your keys stay private.

## Run it

The script searches the folder you start it from, including subfolders, so start it from your vault:

```bash
cd /path/to/your/vault
/path/to/this/repo/.venv/bin/python /path/to/this/repo/notifications.py
```

It has to keep running to send notifications. Each one is also written to `log.txt` in the folder you started it from.
