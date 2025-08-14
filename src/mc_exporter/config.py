from __future__ import annotations
import os
from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()

@dataclass(frozen=True)
class Settings:
    subdomain: str = os.getenv("MC_SUBDOMAIN", "")
    client_id: str = os.getenv("MC_CLIENT_ID", "")
    client_secret: str = os.getenv("MC_CLIENT_SECRET", "")
    account_id: int = int(os.getenv("MC_ACCOUNT_ID", "0") or 0)
    de_key: str = os.getenv("MC_DE_KEY", "")
    page_size: int = int(os.getenv("MC_PAGE_SIZE", "1000") or 1000)
    timeout_connect: int = 10
    timeout_read: int = 60
    out_csv: str = os.getenv("OUT_CSV", "output.csv")
    csv_delim: str = os.getenv("CSV_DELIM", ";")

    @property
    def timeout(self) -> tuple[int, int]:
        return (self.timeout_connect, self.timeout_read)
