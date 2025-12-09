from sqlalchemy import select, update
from sqlalchemy.dialects.postgresql import insert as pg_insert
from ..models.vendor import Vendor, Address, Contact
from ..db import database_connector


class VendorRepository:
    async def create(self, **vendor_data) -> Vendor:
        """
        Creates a vendor record

        """
        async with database_connector.get_async_session() as session:
            addresses_data = vendor_data.pop("addresses", [])
            contacts_data = vendor_data.pop("contacts", [])

            vendor = Vendor(**vendor_data)
            session.add(vendor)
            await session.flush()

            for addr in addresses_data:
                address = Address(**addr, vendor_id=vendor.id)
                session.add(address)

            for contact in contacts_data:
                contact_instance = Contact(**contact, vendor_id=vendor.id)
                session.add(contact_instance)
            await session.commit()
            await session.refresh(vendor)
            return vendor

    async def update(self, vendor_id: int, **vendor_data) -> Vendor | None:
        """Update any vendor field.

        Returns the updated Vendor (with relationships loaded) or None if
        no vendor with the provided id exists.
        """

        async with database_connector.get_async_session() as session:
            vendor = (
                await session.execute(
                    select(Vendor).where(Vendor.id == vendor_id)
                )
            ).scalar_one_or_none()
            if vendor is None:
                return
            addresses_datas = vendor_data.pop("addresses", [])
            contacts_data = vendor_data.pop("contacts", [])
            for address_data in addresses_datas:
                address = Address(**address_data, vendor_id=vendor_id)
                session.add(address)

            for contact_data in contacts_data:
                case_contact = Contact(**contact_data, vendor_id=vendor_id)
                session.add(case_contact)
            res = await session.execute(
                update(Vendor)
                .where(Vendor.id == vendor_id)
                .values(**vendor_data)
                .returning(Vendor)
            )
            await session.commit()
            await session.refresh(vendor)
            return res.scalar_one()

    async def update_name(self, vendor_id: int, company_name: str) -> Vendor | None:
        """Update only the vendor's company_name without modifying any other fields."""
        async with database_connector.get_session() as session:
            stmt = (
                select(Vendor)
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
                .where(Vendor.company_name == company_name)
            )
            result = await session.execute(stmt)
            return result.scalar_one_or_none()


vendor_repository = VendorRepository()
