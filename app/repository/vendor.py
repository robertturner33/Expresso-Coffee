from ..models.vendor import Vendor, Address, Contact
from ..db import database_connector


class VendorRepository:
    async def create(self, **vendor_data) -> Vendor:
        addresses_data = vendor_data.pop("addresses", [])
        contacts_data = vendor_data.pop("contacts", [])

        async with database_connector.get_session() as session:
            new_vendor = Vendor(**vendor_data)
            for addr in addresses_data:
                address = Address(**addr)
                new_vendor.addresses.append(address)

            for contact in contacts_data:
                contact_obj = Contact(**contact)
                new_vendor.contacts.append(contact_obj)

            session.add(new_vendor)
            await session.commit()
            await session.refresh(new_vendor)
            return new_vendor


vendor_repository = VendorRepository()
