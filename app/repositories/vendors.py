from sqlalchemy.future import select
from sqlalchemy.orm import selectinload
from ..models.vendor import Vendor, Address, Contact
from ..db import database_connector


class VendorRepository:
    async def create(self, **vendor_data) -> Vendor:
        """
        Creates a vendor record

        """
        addresses_data = vendor_data.pop("addresses", [])
        contacts_data = vendor_data.pop("contacts", [])

        async with database_connector.get_async_session() as session:
            new_vendor = Vendor(**vendor_data)

            for addr in addresses_data:
                new_vendor.addresses.append(Address(**addr))
            for contact in contacts_data:
                new_vendor.contacts.append(Contact(**contact))

            session.add(new_vendor)
            await session.commit()
            await session.refresh(new_vendor)
            stmt = (
                select(Vendor)
                .options(selectinload(Vendor.addresses), selectinload(Vendor.contacts))
                .where(Vendor.id == new_vendor.id)
            )

            result = await session.execute(stmt)
            vendor_with_relationships = result.scalar_one()
            return vendor_with_relationships

    async def update(self, vendor_id: int, **vendor_data) -> Vendor | None:
        """Update any vendor field.

        Returns the updated Vendor (with relationships loaded) or None if
        no vendor with the provided id exists.
        """
        addresses_data = (
            vendor_data.pop("addresses") if "addresses" in vendor_data else None
        )
        contacts_data = (
            vendor_data.pop("contacts") if "contacts" in vendor_data else None
        )

        async with database_connector.get_async_session() as session:
            stmt = (
                select(Vendor)
                .options(selectinload(Vendor.addresses), selectinload(Vendor.contacts))
                .where(Vendor.id == vendor_id)
            )

            result = await session.execute(stmt)
            vendor = result.scalar_one_or_none()

            if vendor is None:
                return None
            if "company_name" in vendor_data:
                vendor.company_name = vendor_data["company_name"]

            if addresses_data is not None:
                vendor.addresses[:] = []
                for addr in addresses_data:
                    vendor.addresses.append(Address(**addr))

            if contacts_data is not None:
                vendor.contacts[:] = []
                for contact in contacts_data:
                    vendor.contacts.append(Contact(**contact))

            session.add(vendor)
            await session.commit()
            await session.refresh(vendor)

            stmt = (
                select(Vendor)
                .options(selectinload(Vendor.addresses), selectinload(Vendor.contacts))
                .where(Vendor.id == vendor.id)
            )
            result = await session.execute(stmt)
            updated_vendor = result.scalar_one()
            return updated_vendor

    async def update_name(self, vendor_id: int, company_name: str) -> Vendor | None:
        """Update only the vendor's company_name without modifying any other fields."""
        async with database_connector.get_session() as session:
            stmt = (
                select(Vendor)
                .options(selectinload(Vendor.addresses), selectinload(Vendor.contacts))
                .where(Vendor.id == vendor_id)
            )

            result = await session.execute(stmt)
            vendor = result.scalar_one_or_none()

            if vendor is None:
                return None

            vendor.company_name = company_name

            session.add(vendor)
            await session.commit()
            await session.refresh(vendor)

            stmt = (
                select(Vendor)
                .options(selectinload(Vendor.addresses), selectinload(Vendor.contacts))
                .where(Vendor.id == vendor.id)
            )
            result = await session.execute(stmt)
            updated_vendor = result.scalar_one()
            return updated_vendor

    async def get_by_name(self, company_name: str) -> Vendor | None:
        """Retrieve a vendor by company_name. Returns None if not found."""
        async with database_connector.get_session() as session:
            stmt = (
                select(Vendor)
                .options(selectinload(Vendor.addresses), selectinload(Vendor.contacts))
                .where(Vendor.company_name == company_name)
            )
            result = await session.execute(stmt)
            return result.scalar_one_or_none()


vendor_repository = VendorRepository()
