# TypeScript: Nullables

Infrastructure wrappers are
[Nullables](https://www.jamesshore.com/v2/projects/nullables/testing-without-mocks):
production code that can be switched off. Use them in tests instead of mocks.

- `create()` connects to the real world, `createNull()` does not.
- Stub only the third-party code at the lowest level, e.g. `fetch`, never the
  wrapper itself. Its own code runs in both variants.
- Configure `createNull()` in terms of the wrapper's caller, with defaults for
  everything.
- Track output that cannot be read back as data, in terms of the domain.
- Test the wrapper itself against the real thing or a local substitute, e.g. a
  temporary file or a local HTTP server. All other tests use `createNull()`.

```typescript
export class OutputTracker<T> {
  readonly data: T[] = [];

  constructor(target: EventTarget, type: string) {
    target.addEventListener(type, (event) =>
      this.data.push((event as CustomEvent<T>).detail),
    );
  }
}
```

Example:

```typescript
type Refund = Readonly<{ orderId: string; idempotencyKey: string }>;

type Fetch = (url: string, init: RequestInit) => Promise<Response>;

class PaymentGateway {
  static create({ baseUrl }: { baseUrl: string }) {
    return new PaymentGateway(baseUrl, (url, init) => fetch(url, init));
  }

  static createNull({ isAvailable = true } = {}) {
    const status = isAvailable ? 204 : 503;
    return new PaymentGateway(
      "https://payment.invalid",
      async () => new Response(null, { status }),
    );
  }

  #baseUrl;
  #fetch;
  #output = new EventTarget();

  private constructor(baseUrl: string, fetch: Fetch) {
    this.#baseUrl = baseUrl;
    this.#fetch = fetch;
  }

  async refund(refund: Refund): Promise<void> {
    const response = await this.#fetch(`${this.#baseUrl}/refunds`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "Idempotency-Key": refund.idempotencyKey,
      },
      body: JSON.stringify({ orderId: refund.orderId }),
    });
    if (!response.ok) {
      throw new Error(`Refund failed with status ${response.status}`);
    }

    this.#output.dispatchEvent(new CustomEvent("refunded", { detail: refund }));
  }

  trackRefunds() {
    return new OutputTracker<Refund>(this.#output, "refunded");
  }
}
```
