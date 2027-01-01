# TypeScript: Process Manager with Timers

- [Process Store](#process-store)
- [Application](#application)
- [Composition and Tests](#composition-and-tests)

Use this variant of the [process manager](process-manager.md) only when it has
timers or its events must not get lost. Timers must survive a restart. It needs
an [event consumer](event-consumer.md) to deliver the events.

## Process Store

An instance is stored with its state, because fired timers are not in the event
store. It also contains the armed timers and the position of its last event, so
that events delivered again are skipped. Ended instances are kept, so that late
events do not start them again.

```typescript
export type ProcessInstance<S, T extends string> = Readonly<{
  id: string;
  state: S;
  timers: readonly Readonly<{ timer: T; dueAt: Date }>[];
  position: SequencePosition;
}>;

// Implement it as Nullable
export interface ProcessStore<S, T extends string> {
  load(id: string): Promise<ProcessInstance<S, T> | undefined>;
  findDue(now: Date): Promise<readonly ProcessInstance<S, T>[]>;
  save(instance: ProcessInstance<S, T>): Promise<void>;
}
```

## Application

Dispatch the commands before saving the instance. After a crash in between, they
are dispatched again instead of being lost, so the receiving commands must
accept a repetition without events.

Example, with `Dispatch` from [Event Delivery](event-delivery.md):

```typescript
type OrderProcessInstance = ProcessInstance<
  OrderProcessState,
  OrderTimer["timer"]
>;

class OrderProcess {
  #store;
  #dispatch;
  #now;

  constructor(
    store: ProcessStore<OrderProcessState, OrderTimer["timer"]>,
    dispatch: Dispatch<OrderCommand>,
    now = () => new Date(),
  ) {
    this.#store = store;
    this.#dispatch = dispatch;
    this.#now = now;
  }

  async handle({ event, position }: SequencedEvent<OrderEvent>) {
    const id = event.data.orderId; // correlatedBy
    let instance = await this.#store.load(id);
    // startsWhen
    if (!instance && event.type === "order-placed") {
      instance = { id, state: initialState, timers: [], position: 0 };
    }
    if (!instance || position <= instance.position) return;

    await this.#advance({ ...instance, position }, event);
  }

  async handleDueTimers() {
    const now = this.#now();
    for (let instance of await this.#store.findDue(now)) {
      const dueTimers = instance.timers
        .filter(({ dueAt }) => dueAt <= now)
        .toSorted((a, b) => a.dueAt.getTime() - b.dueAt.getTime());
      for (const dueTimer of dueTimers) {
        // a previous timer may have cancelled or set this one again
        if (!instance.timers.includes(dueTimer)) continue;

        const timers = instance.timers.filter((t) => t !== dueTimer);
        const trigger = { type: "timer", timer: dueTimer.timer } as const;
        instance = await this.#advance({ ...instance, timers }, trigger);
      }
    }
  }

  async #advance(
    instance: OrderProcessInstance,
    trigger: Trigger<OrderEvent, OrderTimer>,
  ): Promise<OrderProcessInstance> {
    if (isEnded(instance.state)) return instance;

    const reaction = react(instance.state, trigger);
    const state = evolve(instance.state, trigger);
    await this.#dispatch(reaction.commands);

    const { setTimers, cancelTimers } = reaction;
    const replaced = [...setTimers, ...cancelTimers];
    const timers = isEnded(state)
      ? []
      : [
          ...instance.timers.filter((t) => !replaced.includes(t.timer)),
          ...setTimers.map((timer) => ({
            timer,
            dueAt: getDueAt(timer, this.#now()),
          })),
        ];
    const advanced = { ...instance, state, timers };
    await this.#store.save(advanced);
    return advanced;
  }
}

function getDueAt(timer: OrderTimer["timer"], now: Date): Date {
  const dueAt = new Date(now);
  switch (timer) {
    case "time-to-ship":
      // days are calendar days, not 24 hours
      dueAt.setDate(dueAt.getDate() + 2);
      return dueAt;
    case "time-to-bill":
      dueAt.setHours(dueAt.getHours() + 1);
      return dueAt;
  }
}
```

## Composition and Tests

Events and timers change the same instance, so run them one after the other in
the same polling:

```typescript
startPolling(async () => {
  await orderProcessConsumer.run();
  await orderProcess.handleDueTimers();
}, console.error);
```

Test `react`, `evolve` and `isEnded` with the scenarios. Test the class only for
what they do not cover: correlation, start, skipped repetitions and timers, with
a fixed time passed as `now`.
