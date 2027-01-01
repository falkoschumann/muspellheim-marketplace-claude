# TypeScript: Event Store

- [Interface](#interface)
- [Implementation](#implementation)
- [Use in Tests](#use-in-tests)

## Interface

That store saves an event stream and follows the
[Dynamic Consistency Boundaries Specification](https://dcb.events/specification/).
An alternative store implementation load and save the state instead of the
events.

```typescript
export type QueryItem = Readonly<
  { types: string[] } | { tags: string[] } | { types: string[]; tags: string[] }
>;

export type EventQuery = Readonly<{
  items: readonly QueryItem[];
}>;

export class Query {
  static fromItems(...items: readonly QueryItem[]) {
    if (items.length === 0) {
      throw new TypeError("Items is empty");
    }

    return new Query(items);
  }

  static all() {
    return new Query([]);
  }

  readonly items: readonly QueryItem[];
  readonly isAll: boolean;

  private constructor(items: readonly QueryItem[]) {
    this.items = items;
    this.isAll = items.length === 0;
  }
}

export type ReadOptions = Readonly<{
  after?: SequencePosition;
  limit?: number;
}>;

export type SequencePosition = number;
export type SequencedEvent<E extends Event> = Readonly<{
  event: E;
  position: SequencePosition;
}>;

export type AppendCondition = Readonly<{
  failIfEventsMatch: Query;
  after?: SequencePosition;
}>;

export interface EventStore {
  read<E extends Event>(
    query: Query,
    options?: ReadOptions,
  ): Promise<SequencedEvent<E>[]>;
  append<E extends Event>(
    events: E | readonly E[],
    condition?: AppendCondition,
  ): Promise<void>;
}
```

## Implementation

An implementation is a [Nullable](nullables.md). The append condition is also
checked by `createNull()`, because only the file access is stubbed.

Example for a single process, which stores one event per line. The synchronous
file access ensures that nothing happens between checking the condition and
appending the events. With a database, use a transaction instead.

```typescript
import { appendFileSync, readFileSync } from "node:fs";

type File = Readonly<{
  read: () => string;
  append: (content: string) => void;
}>;

export class FileEventStore implements EventStore {
  static create({ path }: { path: string }) {
    return new FileEventStore({
      // a+ creates the file if it does not exist
      read: () => readFileSync(path, { encoding: "utf8", flag: "a+" }),
      append: (content) => appendFileSync(path, content),
    });
  }

  static createNull({ events = [] }: { events?: readonly Event[] } = {}) {
    let file = serialize(events);
    return new FileEventStore({
      read: () => file,
      append: (content) => {
        file += content;
      },
    });
  }

  #file;

  private constructor(file: File) {
    this.#file = file;
  }

  async read<E extends Event>(query: Query, options?: ReadOptions) {
    return this.#find<E>(query, options);
  }

  async append<E extends Event>(
    events: E | readonly E[],
    condition?: AppendCondition,
  ) {
    if (condition) {
      const { failIfEventsMatch, after } = condition;
      if (this.#find(failIfEventsMatch, { after, limit: 1 }).length > 0) {
        throw new Error("Append condition failed");
      }
    }

    this.#file.append(serialize([events].flat() as E[]));
  }

  #find<E extends Event>(
    query: Query,
    { after = 0, limit }: ReadOptions = {},
  ): SequencedEvent<E>[] {
    return this.#file
      .read()
      .split("\n")
      .filter((line) => line !== "")
      .map((line, index) => ({
        event: JSON.parse(line) as E,
        position: index + 1,
      }))
      .filter(
        ({ event, position }) => position > after && matches(query, event),
      )
      .slice(0, limit);
  }
}

function serialize(events: readonly Event[]): string {
  return events.map((event) => `${JSON.stringify(event)}\n`).join("");
}

function matches(query: Query, event: Event): boolean {
  return (
    query.isAll ||
    query.items.some(
      (item) =>
        (!("types" in item) || item.types.includes(event.type)) &&
        (!("tags" in item) ||
          item.tags.every((tag) => event.tags?.includes(tag))),
    )
  );
}
```

## Use in Tests

Pass the history to `createNull()` and read new events back from the store:

```typescript
test("cancels a placed order", async () => {
  const placed = createOrderPlaced({ orderId: "4711" });
  const store = FileEventStore.createNull({ events: [placed] });
  const service = new OrderService(store);

  const status = await service.handle({
    type: "cancel-order",
    data: { orderId: "4711", reason: "changed mind" },
  });

  expect(status).toEqual(success());
  const events = await store.read(Query.all(), { after: 1 });
  expect(events.map((e) => e.event)).toEqual([
    {
      type: "order-cancelled",
      data: { orderId: "4711", reason: "changed mind" },
      tags: ["orderId:4711"],
    },
  ]);
});
```
