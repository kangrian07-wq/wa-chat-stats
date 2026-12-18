# wa-chat-stats

Parse a WhatsApp chat export into statistics and CSV — **locally**.
Nothing is uploaded anywhere; pure Python standard library.

## Try it in 1 minute

In WhatsApp: open a chat → More → Export chat → Without media. Then:

```sh
python3 wa_chat_stats.py "WhatsApp Chat with Ani.txt"
python3 wa_chat_stats.py chat.txt --csv messages.csv
```

```json
{
  "total_messages": 3,
  "system_notices": 1,
  "media_omitted": 1,
  "per_sender": { "Ani": 2, "Budi": 1 },
  "words_per_sender": { "Ani": 5, "Budi": 5 }
}
```

## Details

- Android and iOS export formats, multi-line messages, system notices
- Per-sender message and word counts, media count, date range
- CSV export for spreadsheets or your own analysis
- Works on group chats too

## Tests

```sh
python3 -m unittest -q
```

MIT licensed.
