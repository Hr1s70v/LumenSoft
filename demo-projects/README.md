# demo-projects

Sample integrations, kept in the open so that customers evaluating LumenDesk
have something to run that is not "hello world".

Most of these talk to a **pilot sandbox** rather than a real deployment. See
[Sandbox setup](https://hr1s70v.github.io/LumenSoft/docs/guides/sandbox-setup.html)
for what a sandbox is and how to get one.

---

## The shared sandbox account

The sandbox is seeded with a single low-privilege customer account so that
anyone can pick up a sample and run it without provisioning anything:

```
customer: LumenSoft Sandbox
username: demo.customer
```

The password is in the sandbox setup guide. It is a customer account — it can
read its own ticket history and nothing else.

---

## What is in here

| Project | Language | What it shows |
| --- | --- | --- |
| `ticket-export` | Python | Exporting a customer's ticket history to CSV |
| `webhook-relay` | Python | Receiving LumenDesk webhooks and forwarding them |
| `status-board` | HTML/JS | A wallboard for open ticket counts |
| `api-client` | Python | The REST API wrapper the other samples use |

If you are here for the REST API rather than the web interface, start with
[`api-client`](api-client/) — it is where the token exchange is written down.

`ticket-export` is the one most people actually look at. It signs in as the
shared sandbox account and downloads that tenant's history:

```bash
python -m ticket_export --user demo.customer
```

---

## A note on the sandbox data

The seeded tenants are invented. **LumenSoft Sandbox** is a tenant we created for
exactly this purpose. The others — Northwind Logistics, Balkan Freight Partners
— are examples that came with the 2018 seed script and nobody has got round to
renaming. None of them correspond to a real company, and no real customer data
is ever placed in a sandbox.

---

## Contributing

These are sample projects, not supported products. Fixes are welcome. If you
want something added because you are evaluating the product, ask your account
manager — that is a feature request, and it goes to a different list.
