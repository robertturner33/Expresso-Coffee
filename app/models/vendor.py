from sqlalchemy import Integer, String, ForeignKey
from .base import BaseORMModel
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.orm import validates


class Vendor(BaseORMModel):
    __tablename__ = "vendors"

    company_name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)

    addresses: Mapped[list["Address"]] = relationship(
        back_populates="vendor",
        cascade="all, delete-orphan",
        lazy="immediate",
    )
    contacts: Mapped[list["Contact"]] = relationship(
        back_populates="vendor",
        cascade="all, delete-orphan",
        lazy="immediate",
    )


class Address(BaseORMModel):
    __tablename__ = "addresses"

    street: Mapped[String] = mapped_column(String(50), nullable=False)
    unit: Mapped[String] = mapped_column(String(50), nullable=True)
    city: Mapped[String] = mapped_column(String(50), nullable=False)
    state: Mapped[String] = mapped_column(String(50), nullable=False)
    zip: Mapped[String] = mapped_column(String(50), nullable=False)
    vendor_id: Mapped[int] = mapped_column(
        ForeignKey("vendors.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )
    vendor: Mapped["Vendor"] = relationship(back_populates="addresses")


class Contact(BaseORMModel):
    __tablename__ = "contacts"

    name: Mapped[String] = mapped_column(String(50), nullable=True)
    email: Mapped[String] = mapped_column(String(100), nullable=True)
    title: Mapped[String] = mapped_column(String(50), nullable=False)
    phone_number: Mapped[String] = mapped_column(String(50), nullable=True)
    vendor_id: Mapped[int] = mapped_column(
        ForeignKey("vendors.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )
    vendor: Mapped["Vendor"] = relationship(back_populates="contacts")

__all__ = ['Vendor']
