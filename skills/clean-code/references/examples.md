# Before and after

Made-up code. In each pair, both versions do the same thing.

## One function, three jobs (TypeScript)

Before:

```ts
function proc(d: any, f: boolean) {
  let t = 0;
  if (d) {
    if (d.items) {
      for (const i of d.items) {
        if (i.qty > 0) t += i.qty * i.p;
      }
    }
  }
  if (f) t = t * 0.9;
  return Math.round(t * 100) / 100;
}
```

After:

```ts
type Line = { quantity: number; unitPrice: number };

const MEMBER_DISCOUNT = 0.1; // Agreed with the shop owner. Applies before tax.

function basketTotal(lines: Line[]): number {
  return roundToCents(sumOfLines(lines));
}

function memberBasketTotal(lines: Line[]): number {
  return roundToCents(sumOfLines(lines) * (1 - MEMBER_DISCOUNT));
}

function sumOfLines(lines: Line[]): number {
  return lines
    .filter((line) => line.quantity > 0)
    .reduce((sum, line) => sum + line.quantity * line.unitPrice, 0);
}

function roundToCents(amount: number): number {
  return Math.round(amount * 100) / 100;
}
```

The `true` at the call site is gone, and the 10% has a name and a reason. The check for missing data moved to the edge, where the order is first read. If callers can still pass nothing, that check has to exist there before you remove it here.

## Odd cases first (Python)

Before:

```python
def can_borrow(member, book):
    if member["active"]:
        if len(member["loans"]) < 5:
            if not book["reserved_by"] or book["reserved_by"] == member["id"]:
                return True
            else:
                return False
        else:
            return False
    else:
        return False
```

After:

```python
MAX_LOANS = 5


def can_borrow(member, book):
    if not member["active"]:
        return False
    if len(member["loans"]) >= MAX_LOANS:
        return False
    return not is_reserved_by_someone_else(book, member)


def is_reserved_by_someone_else(book, member):
    return bool(book["reserved_by"]) and book["reserved_by"] != member["id"]
```

## An error nobody sees (Python)

Before:

```python
def load_rates(path):
    try:
        return json.load(open(path))
    except Exception:
        return {}
```

A missing file now looks the same as "no rates", and every price comes out wrong. This one can't be fixed without changing behaviour, so tell the user and make it a separate change:

```python
def load_rates(path):
    try:
        with open(path, encoding="utf-8") as file:
            return json.load(file)
    except (OSError, json.JSONDecodeError) as error:
        raise RatesUnavailable(f"Couldn't read exchange rates from {path}") from error
```

## Alike, and not the same rule

```ts
const canCancelBooking = (hoursLeft: number) => hoursLeft >= 24;
const canChangeMeal = (hoursLeft: number) => hoursLeft >= 24;
```

Leave these. The hotel sets one and the kitchen sets the other, and one day only one of them will change.
