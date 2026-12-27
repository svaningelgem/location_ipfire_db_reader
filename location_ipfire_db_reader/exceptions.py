from dataclasses import dataclass

__all__ = ["IPAddressError", "LocationIPFireDBReaderException", "UnknownASNName"]


class LocationIPFireDBReaderException(Exception): ...


# Not frozen: Python sets `__traceback__` on an exception that leaves a context manager.
@dataclass(unsafe_hash=True)
class UnknownASNName(LocationIPFireDBReaderException):
    asn: int

    def __str__(self) -> str:
        return f"Cannot find the name for the ASN with id {self.asn}"


@dataclass(unsafe_hash=True)
class IPAddressError(LocationIPFireDBReaderException):
    ip: str

    def __str__(self) -> str:
        return (
            f"No information could be found for '{self.ip}'. Likely this is a reserved IP?\n"
            "more information about reserved ips can be found here: https://en.wikipedia.org/wiki/Reserved_IP_addresses)\n"
        )
