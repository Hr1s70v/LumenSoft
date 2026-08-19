# Accounts and usernames

Your first morning is mostly this. Everything below is the convention we have
settled on; it is not always what the older systems contain, and the section on
legacy accounts explains why.

Ask Radostina if something you need is missing. Ask Georgi if something you have
does not work.

---

## Your staff account

Your staff account name follows a fixed pattern:

```
firstname.lastname      →  ivan.dimitrov
```

Both parts are lowercase, transliterated to Latin, with any diacritics dropped.
There is no middle initial. If two people share a name — it has happened — the
second one gets their middle initial appended:

```
firstname.m.lastname    →  maria.k.ivanova
```

Your staff account is what you use for **everything internal**: your laptop,
the staff directory, LumenPortal, the internal network, the shared drives, and
the issue tracker.

---

## Customer and shared accounts

Not every account belongs to a person. Some belong to a *purpose*, and those
are named for what they are for rather than for who is using them:

```
purpose.role            →  demo.customer, billing.admin, alerts.agent
```

The rule is simple: if more than one human could legitimately sign in to it, it
is named for the purpose, not the person. Before you provision a shared account,
ask yourself whether it has a real name attached to it — if so, it is a person's
account and it should look like one.

These accounts are the ones we most often have to write down somewhere, because
a shared account nobody can remember the name of is worse than useless. So they
are also the ones you will most often find documented in the product
documentation, in a sandbox guide, or in a sample project. That is expected, and
it is why the passwords on those accounts are chosen to be worthless.

---

## Legacy accounts (2018–2021)

Accounts created before the 2022 rename use a different pattern:

```
firstinitial + lastname  →  ipetrova, idimitrov, dvasilev
```

All lowercase, no separator, no dots. If you find one of these on an older
system, do not rename it — the rename is manual and has to be coordinated with
whatever else references it. Note it and move on.

When we do get round to replacing one, the person keeps their legacy address as
an alias for a year, which is the reason you will occasionally see mail
delivered to a name that looks nothing like the pattern above.

---

## Role-based and service accounts

Some accounts are not signed in to by a person at all:

- Shared mailboxes, named for the function: `support@`, `security@`, `sales@`
- Service accounts for automation, owned by a team and recorded in that team's
  runbook
- Departmental accounts used by whichever colleague is on shift

Service accounts do not get passwords stored in the handbook, in the website, or
in a repository. They live in the password manager, in the team's vault. If you
find one written down anywhere else, that is a problem worth mentioning to
Georgi rather than a shortcut worth using.

---

## Passwords

- Individual accounts: password manager, generated, never reused
- Shared accounts: generated, rotated when someone leaves the group
- Sandbox and demo accounts: chosen to be useless, and published on purpose
  (see the sandbox setup guide)

The distinction matters. A sandbox credential is published because the data
behind it is invented and the account can reach nothing else. The moment an
account can reach something real, it stops being a credential we publish.

---

## Things that are not accounts

Worth stating, because it comes up:

- The website and the handbook are public. Anyone can read them. That is the
  point.
- The presence of a name in the staff directory is not a credential.
- An email address at our domain is not a credential on its own. It is
  frequently half of one, which is the entire reason the password manager
  exists.

---

<sub>Last updated 2026-08-19 by Radostina Dimova.</sub>
