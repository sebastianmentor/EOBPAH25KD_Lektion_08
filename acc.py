from typing import Protocol

class HasDeposit(Protocol):
    def deposit(self, amount:int) -> bool:
        ...


class Account:
    def __init__(self, id:int):
        self.id:int = id

    
class SalaryAccount(Account):
    def __init__(self, id, salary_per_month:int):
        super().__init__(id)
        self.salary:int = salary_per_month

    def deposit(self, amount:int) -> bool:
        ...