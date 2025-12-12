from typing import Protocol

class CampaingePrice(Protocol):
    def get_price(self) -> float:...

class PercentCampainge:
    ...

class TwoForOne:
    ...

