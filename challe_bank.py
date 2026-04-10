from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal, InvalidOperation
from getpass import getpass
from itertools import islice
from typing import Protocol, Iterator


# =========================
# Hjälpfunktioner / typer
# =========================

Money = Decimal


def to_money(value: str) -> Money:
    """
    Konverterar en sträng till Decimal och säkerställer att beloppet är positivt.
    """
    try:
        amount = Decimal(value)
    except InvalidOperation as exc:
        raise ValueError("Ogiltigt belopp.") from exc

    if amount <= 0:
        raise ValueError("Beloppet måste vara större än 0.")

    return amount.quantize(Decimal("0.01"))


def format_money(amount: Money) -> str:
    return f"{amount:.2f} kr"


# =========================
# Protokoll (Pythonic)
# =========================

class HistoryProvider(Protocol):
    """
    Allt som kan leverera transaktioner kan följa detta protokoll.
    Det här är ett pythonic alternativ till att tvinga fram arv.
    """

    def iter_transactions(self) -> Iterator["Transaction"]:
        ...


# =========================
# Datamodeller
# =========================

@dataclass(slots=True)
class Transaction:
    timestamp: datetime
    kind: str
    amount: Money
    balance_after: Money

    def __str__(self) -> str:
        return (
            f"[{self.timestamp:%Y-%m-%d %H:%M:%S}] "
            f"{self.kind:<9} {format_money(self.amount):>12} | "
            f"Saldo: {format_money(self.balance_after)}"
        )


@dataclass(slots=True)
class Account:
    account_id: int
    owner: str
    pin: str
    balance: Money = Decimal("0.00")
    _transactions: list[Transaction] = field(default_factory=list)

    def deposit(self, amount: Money) -> None:
        if amount <= 0:
            raise ValueError("Insättning måste vara större än 0.")

        self.balance += amount
        self._transactions.append(
            Transaction(
                timestamp=datetime.now(),
                kind="INSÄTTNING",
                amount=amount,
                balance_after=self.balance,
            )
        )

    def withdraw(self, amount: Money) -> None:
        if amount <= 0:
            raise ValueError("Uttag måste vara större än 0.")
        if amount > self.balance:
            raise ValueError("Otillräckligt saldo.")

        self.balance -= amount
        self._transactions.append(
            Transaction(
                timestamp=datetime.now(),
                kind="UTTAG",
                amount=amount,
                balance_after=self.balance,
            )
        )

    def iter_transactions(self) -> Iterator[Transaction]:
        """
        Generator som yield:ar transaktioner en i taget.
        """
        for tx in self._transactions:
            yield tx


# =========================
# Bankomat / systemlogik
# =========================

@dataclass
class ATM:
    accounts: dict[int, Account] = field(default_factory=dict)
    _next_id: int = 1001

    def create_account(self, owner: str, pin: str) -> Account:
        if len(pin) != 4 or not pin.isdigit():
            raise ValueError("PIN måste bestå av exakt 4 siffror.")

        account = Account(
            account_id=self._next_id,
            owner=owner.strip(),
            pin=pin,
        )
        self.accounts[self._next_id] = account
        self._next_id += 1
        return account

    def login(self, account_id: int, pin: str) -> Account | None:
        account = self.accounts.get(account_id)
        if account and account.pin == pin:
            return account
        return None

    def list_accounts(self) -> list[str]:
        """
        Exempel på comprehension:
        Skapar en lista av snygga presentationssträngar.
        """
        return [
            f"Konto {acc.account_id} | Ägare: {acc.owner} | Saldo: {format_money(acc.balance)}"
            for acc in self.accounts.values()
        ]

    def total_bank_balance(self) -> Money:
        """
        Exempel på generator expression.
        """
        return sum((acc.balance for acc in self.accounts.values()), start=Decimal("0.00"))

    def accounts_with_balance(self) -> dict[int, Money]:
        """
        Exempel på dict comprehension.
        """
        return {
            acc.account_id: acc.balance
            for acc in self.accounts.values()
            if acc.balance > 0
        }


# =========================
# Funktioner som använder Protocol
# =========================

def print_history(source: HistoryProvider, limit: int | None = None) -> None:
    """
    Tar emot vad som helst som följer HistoryProvider-protokollet.
    Vi bryr oss inte om klasshierarki, bara om objektet kan iterera transaktioner.
    """
    transactions = source.iter_transactions()

    if limit is not None:
        transactions = islice(transactions, limit)


    for tx in transactions:
        print(tx)
    else:
        print("Ingen transaktionshistorik ännu.")


def transaction_summary(source: HistoryProvider) -> dict[str, int]:
    """
    Exempel på comprehension + protocol.
    Räknar hur många transaktioner det finns av varje typ.
    """
    tx_list = list(source.iter_transactions())
    kinds = {tx.kind for tx in tx_list}  # set comprehension

    return {
        kind: sum(1 for tx in tx_list if tx.kind == kind)
        for kind in kinds
    }


# =========================
# Menyer
# =========================

def prompt_int(message: str) -> int:
    while True:
        raw = input(message).strip()
        try:
            return int(raw)
        except ValueError:
            print("Du måste skriva ett heltal.")


def prompt_money(message: str) -> Money:
    while True:
        raw = input(message).strip().replace(",", ".")
        try:
            return to_money(raw)
        except ValueError as exc:
            print(exc)


def create_account_menu(atm: ATM) -> None:
    print("\n--- Skapa konto ---")
    owner = input("Namn: ").strip()
    pin = getpass("Välj PIN (4 siffror): ").strip()

    try:
        account = atm.create_account(owner, pin)
    except ValueError as exc:
        print(f"Fel: {exc}")
        return

    print(f"Konto skapat! Ditt kontonummer är: {account.account_id}")


def login_menu(atm: ATM) -> None:
    print("\n--- Logga in ---")
    account_id = prompt_int("Kontonummer: ")
    pin = getpass("PIN: ").strip()

    account = atm.login(account_id, pin)
    if account is None:
        print("Felaktigt kontonummer eller PIN.")
        return

    print(f"\nVälkommen, {account.owner}!")
    account_menu(account)


def account_menu(account: Account) -> None:
    while True:
        print("\n--- Konto meny ---")
        print("1. Visa saldo")
        print("2. Sätt in pengar")
        print("3. Ta ut pengar")
        print("4. Visa transaktionshistorik")
        print("5. Visa transaktionssammanfattning")
        print("6. Logga ut")

        choice = input("Ditt val: ").strip()

        match choice:
            case "1":
                print(f"Saldo: {format_money(account.balance)}")

            case "2":
                amount = prompt_money("Belopp att sätta in: ")
                try:
                    account.deposit(amount)
                    print(f"Insättning klar. Nytt saldo: {format_money(account.balance)}")
                except ValueError as exc:
                    print(f"Fel: {exc}")

            case "3":
                amount = prompt_money("Belopp att ta ut: ")
                try:
                    account.withdraw(amount)
                    print(f"Uttag klart. Nytt saldo: {format_money(account.balance)}")
                except ValueError as exc:
                    print(f"Fel: {exc}")

            case "4":
                print("\n--- Transaktionshistorik ---")
                print_history(account)

            case "5":
                print("\n--- Transaktionssammanfattning ---")
                summary = transaction_summary(account)
                if not summary:
                    print("Inga transaktioner ännu.")
                else:
                    for kind, count in summary.items():
                        print(f"{kind}: {count}")

            case "6":
                print("Utloggad.")
                break

            case _:
                print("Ogiltigt val.")


def admin_menu(atm: ATM) -> None:
    print("\n--- Översikt över alla konton ---")
    if not atm.accounts:
        print("Det finns inga konton ännu.")
        return

    for row in atm.list_accounts():
        print(row)

    print(f"\nTotalt saldo i banken: {format_money(atm.total_bank_balance())}")

    positive_accounts = atm.accounts_with_balance()
    if positive_accounts:
        print("\nKonton med positivt saldo:")
        for account_id, balance in positive_accounts.items():
            print(f"- Konto {account_id}: {format_money(balance)}")
    else:
        print("\nInga konton har positivt saldo.")


def seed_demo_data(atm: ATM) -> None:
    """
    Lägger in testdata så att programmet blir enklare att demonstrera på lektion.
    """
    a1 = atm.create_account("Alice", "1234")
    a2 = atm.create_account("Bob", "4321")

    a1.deposit(Decimal("1500.00"))
    a1.withdraw(Decimal("200.00"))
    a2.deposit(Decimal("800.00"))


def main() -> None:
    atm = ATM()
    seed_demo_data(atm)

    while True:
        print("\n=== BANKOMAT ===")
        print("1. Skapa konto")
        print("2. Logga in")
        print("3. Visa alla konton (admin/demo)")
        print("4. Avsluta")

        choice = input("Ditt val: ").strip()

        match choice:
            case "1":
                create_account_menu(atm)
            case "2":
                login_menu(atm)
            case "3":
                admin_menu(atm)
            case "4":
                print("Programmet avslutas.")
                break
            case _:
                print("Ogiltigt val.")


if __name__ == "__main__":
    main()