<p align="center">
  <b>English</b> &nbsp;·&nbsp; <a href="README.fa.md">فارسی</a>
</p>

# An example brain

This is the second brain of Sara, who does not exist. She makes ceramic bowls and sells them online, and this folder is two months of her work. Every person and every number in it is made up.

It was built with [Ganjnameh](https://github.com/sysp0/ganjnameh) and is here only to give you ideas. You do not need it for a brain of your own: install the plugin and say "Set up my brain".

The notes are in Persian, because that is what Ganjnameh writes in for now. This table tells you in English what each page shows.

## Start here

| Open | What it shows |
|---|---|
| [The ceramics shop](Brain/work/projects/shop/shop.md) | **The board for today**: the price that is true now, and the old one, moved to the history |
| [The first price](Brain/work/projects/shop/notes/2026-11-05-first-price.md) | A note that another one replaced. It is still there, and it says itself that it no longer holds |
| [The Nowruz set](Brain/work/projects/nowruz/nowruz.md) | A glaze that cracked and was then fixed, and the board that changed with it |
| [Tasks](Brain/work/tasks.md) | Tasks and ideas kept apart, and how each finished task ended |
| [The ceramics pricing expert](Brain/system/experts/ceramic-pricing.md) | An expert Sara made with one sentence: "I want a pricing expert" |
| [Order log](Brain/system/skills/order-log/SKILL.md) | A job that kept coming back, until it became a skill of its own |
| [Mina](Brain/work/people/mina/mina.md) | What Sara learned from one person, with the lesson and the question for next time |
| [Product photography](Brain/work/learning/photography/photography.md) | A learning path that is tied to a goal |
| [The map of files](Brain/map.md) | File names are in English; this page says which file each Persian title is |

## A week in Sara's Telegram

Most days Sara does not open this folder at all. She talks to her bot, which she named [Geli](hermes/SOUL.md), "made of clay":

| When | Sara writes | Geli answers |
|---|---|---|
| Sunday | The second sample held, 1020 degrees worked | Noted. The board of the Nowruz set changed too: it fires at 1020 degrees, not 1050. |
| Tuesday | What happened to the price of the bowls? | 900 thousand toman, since 20 November. Your floor is 695 thousand. |
| Thursday | What's on my list? | One thing: fire the first 12 bowls, by 4 January. |
| Sunday, 18:00 | | 1. I wrote that each firing of the kiln costs about 300 thousand toman. Is that still true? |
| | 1 yes | Confirmed. |

The last message is the librarian's: once a week, and only about things that may no longer be true.

## Try it

Install the plugin, take this folder and ask it something:

```bash
git clone https://github.com/sysp0/ganjnameh-example
cd ganjnameh-example
python3 scripts/brain.py find قیمت کاسه
python3 scripts/brain.py task list
```

Or open the folder in Claude Code and say "Should I give a discount for Nowruz?"

One script makes this whole folder with the real commands: [make_example.py](https://github.com/sysp0/ganjnameh/blob/main/scripts/make_example.py).

## License

[MIT](LICENSE)
