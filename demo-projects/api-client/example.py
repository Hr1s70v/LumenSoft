"""List every ticket visible to the shared sandbox account.

Run it against a sandbox:

    python example.py --user demo.customer --password '<sandbox password>'

The password is in the sandbox setup guide. The account is a customer account,
so this prints the sandbox tenant's tickets and nothing else.
"""

import argparse

import requests


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", default="http://localhost:8000")
    parser.add_argument("--user", default="demo.customer")
    parser.add_argument("--password", required=True)
    args = parser.parse_args()

    response = requests.post(
        f"{args.base}/api/v1/auth/token",
        json={"username": args.user, "password": args.password},
        timeout=10,
    )
    response.raise_for_status()
    token = response.json()["access_token"]

    headers = {"Authorization": f"Bearer {token}"}

    for ticket in requests.get(
        f"{args.base}/api/v1/tickets", headers=headers, timeout=10
    ).json()["tickets"]:
        print(ticket["id"], ticket["status"], ticket["subject"])


if __name__ == "__main__":
    main()
