# The named principles

What each one means, how to spot trouble, and when to leave it alone. They're warnings to think about. None of them is a rule to enforce in a review.

## The four that help every day

| Principle | In plain words | You've lost it when | Leave it when |
|---|---|---|---|
| KISS, keep it simple | Choose the version a tired colleague would understand | You need a diagram to explain an if | The problem really is complicated. Hiding that doesn't help. |
| YAGNI, you aren't gonna need it | Build what's needed today | There's a setting nobody has ever changed, or a "plugin system" with one plugin | It'd be very costly to add later: permissions, audit history, time zones, a unique ID, more than one customer |
| DRY, don't repeat yourself | Each rule or fact lives in one place | Changing the tax rate means editing three files | Two pieces look alike by accident, and will change for different reasons |
| Separation of concerns | Each part has one kind of work, and doesn't reach into the others | A button knows SQL, or a prompt holds the refund rule | It's a 40-line script |

When they disagree, prefer simple over never repeating. Copied code is easier to fix than the wrong shared piece.

## SOLID

Five ideas about classes and modules. They also work for functions and files. In TypeScript and Python you often need no class at all.

| Letter | In plain words | You've lost it when | Leave it when |
|---|---|---|---|
| S, single responsibility | One group of people should be able to ask for changes to it | Accounting and design both keep editing the same file | Splitting it means reading five files to follow one action |
| O, open for extension, closed to change | Adding a new kind shouldn't mean editing the old ones | Every new payment method adds another branch in six places | There are two kinds and there'll never be a third |
| L, Liskov substitution | Anything that claims to be a kind of X must behave like X | A `ReadOnlyFile` that throws when you call `write` | |
| I, interface segregation | Don't make people depend on things they don't use | A test has to fake twelve functions to use one | |
| D, dependency inversion | Rules shouldn't know about the database or supplier. They ask for "something that saves". | You can't test the discount without a database | There's one real version and the tests are fast with it |

## D, in code that calls a model

The one that pays off most in AI products. The rule depends on a small promise, and the supplier sits behind it.

```ts
type ReadTotal = (invoiceText: string) => Promise<number | null>;

async function approve(invoiceText: string, limit: number, readTotal: ReadTotal) {
  const total = await readTotal(invoiceText);
  if (total === null) return "needs a person";
  return total <= limit ? "approved" : "needs a person";
}
```

A test passes `async () => 120`. Production passes the function that calls the model. The rule never learns which supplier you use, so changing it is one edit, and every branch can be tested without paying for a call.

## Using them in a review

Say what will hurt, and mention the name only if it helps. "This breaks SRP" starts an argument. "Every time the email text changes, someone has to edit the payment code" ends one.
