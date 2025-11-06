from sqlalchemy import Column, Integer, String, ForeignKey
from .base import BaseORMModel
from sqlalchemy.orm import relationship
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy.orm import validates


class Vendor(BaseORMModel):
    __tablename__ = "vendors"

    id: Mapped[int] = mapped_column(
        Integer, primary_key=True, autoincrement=True, unique=True
    )
    company_name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)

    addresses: Mapped[list["Address"]] = relationship(
        "Address", back_populates="vendor", cascade="all, delete-orphan"
    )
    contacts: Mapped[list["Contact"]] = relationship(
        "Contact", back_populates="vendor", cascade="all, delete-orphan"
    )

    @validates("contacts")
    def validate_contact_count(self, key, contact):
        """
        Validator to limit the number of contacts to 3.
        This is called when appending to the 'contacts' list.
        """
        if len(self.contacts) >= 3:
            raise ValueError(
                f"Vendor '{self.company_name}' cannot have more than 3 contacts."
            )
        return contact


class Address(BaseORMModel):
    __tablename__ = "addresses"

    id: Mapped[Integer] = mapped_column(Integer, primary_key=True, autoincrement=True)
    street: Mapped[String] = mapped_column(String(50), nullable=False)
    unit: Mapped[String] = mapped_column(String(50), nullable=False)
    city: Mapped[String] = mapped_column(String(50), nullable=False)
    state: Mapped[String] = mapped_column(String(50), nullable=False)
    zip: Mapped[String] = mapped_column(String(50), nullable=False)
    vendor_id: Mapped[int] = mapped_column(
        ForeignKey("vendors.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )
    vendor: Mapped["Vendor"] = relationship("Vendor", back_populates="addresses")


class Contact(BaseORMModel):
    __tablename__ = "contacts"

    id: Mapped[Integer] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[String] = mapped_column(String(50), nullable=False)
    email: Mapped[String] = mapped_column(String(100), nullable=False)
    title: Mapped[String] = mapped_column(String(50), nullable=False)
    phone: Mapped[String] = mapped_column(String(50), nullable=False)
    vendor = relationship("Vendor", back_populates="contacts")
    vendor_id = Column(
        Integer,
        ForeignKey("vendors.id", ondelete="CASCADE"),
        index=True,
    )

    @validates("email", "phone")
    def validate_contact_info(self, key, value):
        if key == "email":
            current_email = value
            current_phone = self.phone
        else:
            current_email = self.email
            current_phone = value

        if not (current_email or current_phone):
            raise ValueError(
                "You must provide either an email address or a phone number for the contact."
            )

        return value
