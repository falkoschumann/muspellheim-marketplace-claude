# TypeScript: Event Store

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
