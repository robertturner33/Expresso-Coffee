from sqlalchemy import Column, Integer, String, ForeignKey
from .base import BaseORMModel
from sqlalchemy.orm import relationship


class Vendor(BaseORMModel):
    __tablename__ = "vendors"

    # id = Column(Integer, primary_key=True, index=True)
    company_name = Column(String, nullable=False)
    addresses = relationship(
        "Address", back_populates="vendor", cascade="all, delete-orphan"
    )
    contacts = relationship(
        "Contact", back_populates="vendor", cascade="all, delete-orphan"
    )


class Address(BaseORMModel):
    __tablename__ = "addresses"

    # id = Column(Integer, primary_key=True, index=True)
    street = Column(String, nullable=False)
    unit = Column(String, nullable=True)
    city = Column(String, nullable=False)
    state = Column(String, nullable=False)
    zip = Column(String, nullable=False)
    vendor = relationship("Vendor", back_populates="addresses")
    vendor_id = Column(
        Integer,
        ForeignKey("vendors.id", ondelete="CASCADE"),
        index=True,
    )


class Contact(BaseORMModel):
    __tablename__ = "contacts"

    # id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    title = Column(String, nullable=False)
    phone = Column(String, nullable=False)
    vendor = relationship("Vendor", back_populates="contacts")
    vendor_id = Column(
        Integer,
        ForeignKey("vendors.id", ondelete="CASCADE"),
        index=True,
    )
