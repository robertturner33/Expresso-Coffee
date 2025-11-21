valid_vendors = [
    {
        "name": "NextGen Logistics",
        "addresses": {
            "street": "980 Distribution Pkwy",
            "city": "Cincinnati",
            "state": "OH",
            "zip": "45202",
        },
        "contacts": [
            {
                "name": "Ava Patel",
                "phone_number": "513-555-6610",
                "email": "ava.patel@nextgenlogistics.com",
                "title": "Vendor Relations Coordinator",
            },
            {
                "name": "Maria Rodriguez",
                "phone_number": "624.555.2390",
                "email": "maria.rodriguez@myfarmtools.com",
                "title": "Sales Representative",
            },
        ],
    },
    {
        "name": "BluePeaks Manufacturing",
        "addresses": [
            {
                "street": "125 Industrial Dr",
                "city": "Indianapolis",
                "state": "IN",
                "zip": "46204-3211",
            },
            {
                "street": "122 Industrial Dr",
                "unit": "Suite 204",
                "city": "Indianapolis",
                "state": "IN",
                "zip": "46204-3211",
            },
        ],
        "contacts": {
            "name": "Marcus Chen",
            "phone_number": "(317) 555-8720",
            "title": "Operations Manager",
        },
    },
    {
        "name": "Evergreen Supply Co.",
        "addresses": {
            "street": "47 Greenway Blvd",
            "city": "Louisville",
            "state": "KY",
            "zip": "40202",
        },
        "contacts": {
            "name": "Sophia Nguyen",
            "phone_number": "502-555-1189",
            "email": "sophia.nguyen@evergreensupply.com",
            "title": "Procurement Lead",
        },
    },
    {
        "name": "UrbanEdge Textiles",
        "addresses": {
            "street": "300 Fabric Row",
            "unit": "Bldg 5, Unit A",
            "city": "Columbus",
            "state": "OH",
            "zip": "43215",
        },
        "contacts": {
            "name": "Ethan Rodriguez",
            "phone_number": "614.555.2390",
            "email": "ethan.rodriguez@urbanedgetextiles.com",
            "title": "Sales Representative",
        },
    },
    {
        "name": "TriState Components",
        "addresses": {
            "street": "2199 Commerce Center Dr",
            "city": "Dayton",
            "state": "OH",
            "zip": "45402-1107",
        },
        "contacts": {
            "name": "Liam Brooks",
            "phone_number": "9375557844",
            "email": "liam.brooks@tristatecomponents.com",
            "title": "Account Executive",
        },
    },
]


vendors_invalid_fields = [
    {
        "name": 55,
        "addresses": {
            "street": "980 Distribution Pkwy",
            "city": "Cincinnati",
            "state": "OH",
            "zip": "45202",
        },
        "contacts": {
            "name": "Ava Patel",
            "phone_number": "513-555-6610",
            "email": "ava.patel@nextgenlogistics.com",
            "title": "Vendor Relations Coordinator",
        },
    },
    {
        "name": "Invalid Address Unit",
        "addresses": {
            "street": "5e01 Harbor Blvd",
            "unit": 25,
            "city": "Chicago",
            "state": "IL",
            "zip": "60606",
        },
        "contacts": {
            "name": "Noah Carter",
            "phone_number": "312-555-7789",
            "email": "noah.carter@clearpathfreight.com",
            "title": "Operations Coordinator",
        },
    },
    {
        "name": "Invalid Address Zip",
        "addresses": {
            "street": "125 Industrial Dr",
            "unit": "12A",
            "city": "Indianapolis",
            "state": "IN",
            "zip": "46A04",
        },
        "contacts": {
            "name": "Marcus Chen",
            "phone_number": "(317) 555-8720",
            "email": "marcus.chen@bluepeakmfg.com",
            "title": "Operations Manager",
        },
    },
    {
        "name": "Invalid Contact Name",
        "addresses": {
            "street": "125 Industrial Dr",
            "unit": "12A",
            "city": "Indianapolis",
            "state": "IN",
            "zip": "46A04",
        },
        "contacts": {
            "name": 56,
            "phone_number": "(310) 555-8720",
            "title": "Shift Manager",
        },
    },
    {
        "name": "Invalid Contact Phone_number",
        "addresses": {
            "street": "47 Greenway Blvd",
            "unit": "5",
            "city": "Louisville",
            "state": "KY",
            "zip": "40202",
        },
        "contacts": {
            "name": "Sophia Nguyen",
            "phone_number": "502-555",
            "title": "Procurement Lead",
        },
    },
    {
        "name": "Invalid Contact Title",
        "addresses": {
            "street": "47 Greenway Blvd",
            "unit": "5",
            "city": "Louisville",
            "state": "KY",
            "zip": "40202",
        },
        "contacts": {
            "name": "Sophia Nguyen",
            "phone_number": "502-555",
            "title": 25,
        },
    },
    {
        "name": "Invalid Contact Email",
        "addresses": {
            "street": "300 Fabric Row",
            "unit": "2",
            "city": "Columbus",
            "state": "OH",
            "zip": "43215",
        },
        "contacts": {
            "name": "Ethan Rodriguez",
            "email": "ethan.rodriguez#urbanedgetextiles.com",
            "title": "Sales Representative",
        },
    },
    {
        "name": "Invalid Address Street",
        "addresses": {
            "street": ["55"],
            "city": "Minicity",
            "state": "IN",
            "zip": "46232",
        },
        "contacts": {
            "name": "Ella Martinez",
            "phone_number": "317-555-9922",
            "email": "ella.martinez@summitdist.com",
            "title": "Distribution Manager",
        },
    },
    {
        "name": "Empty String Address Street",
        "addresses": {
            "street": "",
            "city": "Springfield",
            "state": "IL",
            "zip": "62701",
        },
        "contacts": {
            "name": "Test User",
            "phone_number": "217-555-1234",
            "title": "Manager",
        },
    },
    {
        "name": "Invalid Contact Name Characters",
        "addresses": {
            "street": "123 Main St",
            "city": "Boston",
            "state": "MA",
            "zip": "02101",
        },
        "contacts": {
            "name": "John@Smith123",
            "phone_number": "617-555-1234",
            "title": "Director",
        },
    },
    {
        "name": "Empty String Contact Title",
        "addresses": {
            "street": "456 Oak Ave",
            "city": "Denver",
            "state": "CO",
            "zip": "80202",
        },
        "contacts": {
            "name": "Jane Doe",
            "phone_number": "303-555-5678",
            "title": "",
        },
    },
]


vendors_missing_fields = [
    {
        "addresses": {
            "street": "Missing Vendor Name",
            "city": "Cincinnati",
            "state": "OH",
            "zip": "45202",
        },
        "contacts": {
            "name": "Ava Patel",
            "phone_number": "513-555-6610",
            "email": "ava.patel@nextgenlogistics.com",
            "title": "Vendor Relations Coordinator",
        },
    },
    {
        "name": "Missing Address Street",
        "addresses": {
            "unit": "2B",
            "city": "Chicago",
            "state": "IL",
            "zip": "60606",
        },
        "contacts": {
            "name": "Noah Carter",
            "phone_number": "312-555-7789",
            "email": "noah.carter@clearpathfreight.com",
            "title": "Operations Coordinator",
        },
    },
    {
        "name": "Missing Address City",
        "addresses": {
            "street": "125 Industrial Dr",
            "unit": "12A",
            "state": "IN",
            "zip": "46204",
        },
        "contacts": {
            "name": "Marcus Chen",
            "phone_number": "(317) 555-8720",
            "email": "marcus.chen@bluepeakmfg.com",
            "title": "Operations Manager",
        },
    },
    {
        "name": "Missing Address State",
        "addresses": {
            "street": "47 Greenway Blvd",
            "unit": "5",
            "city": "Louisville",
            "zip": "40202",
        },
        "contacts": {
            "name": "Sophia Nguyen",
            "phone_number": "502-555-7788",
            "email": "sophia.nguyen@evergreensupply.com",
            "title": "Procurement Lead",
        },
    },
    {
        "name": "Missing Address Zip",
        "addresses": {
            "street": "300 Fabric Row",
            "unit": "2",
            "city": "Columbus",
            "state": "OH",
        },
        "contacts": {
            "name": "Ethan Rodriguez",
            "phone_number": "614.555.2390",
            "email": "ethan.rodriguez@urbanedgetextiles.com",
            "title": "Sales Representative",
        },
    },
    {
        "name": "No Contact Email or Phone_number",
        "addresses": {
            "street": "55 Hillside Ave",
            "unit": "7",
            "city": "Indianapolis",
            "state": "IN",
            "zip": "46202",
        },
        "contacts": {
            "name": "Ella Martinez",
            "title": "Distribution Manager",
        },
    },
    {
        "name": "Missing Contact",
        "addresses": {
            "street": "55 Hillside Ave",
            "unit": "7",
            "city": "Indianapolis",
            "state": "IN",
            "zip": "46202",
        },
    },
    {
        "name": "Missing Address",
        "contacts": {
            "name": "Oliver Grant",
            "phone_number": "317-555-8833",
            "email": "oliver.grant@primewholesale.com",
            "title": "Sales Director",
        },
    },
]


def get_random_valid_vendor() -> dict:
    """Returns a valid vendor payload randomly selected from the valid_vendors list."""
    import random

    return random.choice(valid_vendors)
