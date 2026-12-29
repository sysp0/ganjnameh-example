---
name: order-log
description: یک سفارش تازه را بدون مشخصات مشتری ثبت می‌کند. Use when the owner says «سفارش اومد» or «اینو فروختم».
---

# ثبت سفارش

آخرش یک خط در جدول سفارش‌هاست و اگر کاسه‌ای ساختنی باشد، یک کار.

## Steps

1. Take four things from what the owner says: the date, the piece, how many, the price. Ask only for the one that is missing.
2. Never write a customer's name, address or card number. When the message holds one, leave it out and say so.
3. Add one row to `Brain/work/projects/shop/orders.md`.
4. Below the floor price on the board of `shop`? Say it in one line; the owner decides.
5. The piece still has to be made? `python3 scripts/brain.py task add --topic shop --text "…"`.
6. `python3 scripts/brain.py check`.

## Done when

The row is there, it holds nobody's details, and the check says `vault ok`.
