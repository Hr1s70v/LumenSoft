# api-client

A thin Python wrapper around the LumenDesk REST API. The other samples in this
directory use it rather than talking to the API by hand.

The client is not where the interesting parts are. This README is here because
every second person who tries a sample asks the same question, which is how to
get a token.

---

## Getting a token

Everything under `/api/v1` except `/api/v1/` itself wants a bearer token.

Tokens are issued in exchange for a username and password:

```bash
curl -s -X POST http://localhost:8000/api/v1/auth/token \
  -H 'Content-Type: application/json' \
  -d '{"username": "demo.customer", "password": "<sandbox password>"}'
```

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "Bearer",
  "expires_in": 3600
}
```

Send it back as `Authorization: Bearer <token>`. Tokens last an hour.

Which tickets you can see depends on who the token says you are, so a customer
token sees that customer's tickets and nothing else. That is the intended
behaviour and it is worth confirming before you file anything.

---

## The development signing key

Tokens are signed with the deployment's signing key.

A deployment configured by someone who read the operations guide has its own.
A sandbox does not, and neither does anything built straight from the published
image — those fall back to the key the product ships with, which means every
sandbox in existence is signing with the same one:

```
LumenDesk-Dev-Key-2026
```

It has been in the product since the 2018 release and it is the same value in
every sandbox we have ever handed out. It is a HMAC-SHA256 key.

This is fine and it is not fine. It is fine because a sandbox holds invented
tenants and nothing anybody would mind losing. It is not fine in the general
case, which is the entire reason the operations guide spends a page on
generating a key before you take a deployment anywhere near a customer.

---

## Using the client

```python
from lumendesk import Client

client = Client("http://localhost:8000", user="demo.customer", password="...")
for ticket in client.tickets():
    print(ticket["id"], ticket["subject"])
```

The client handles the token exchange and the hour-long expiry for you.

---

## Contributing

Fixes welcome. If the client is missing an endpoint you need, say so — it is
easier to add it here than to have four samples each doing it their own way.
