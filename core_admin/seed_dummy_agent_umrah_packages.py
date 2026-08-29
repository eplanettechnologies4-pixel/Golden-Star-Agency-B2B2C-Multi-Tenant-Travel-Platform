"""
seed_dummy_agent_umrah_packages.py
Run from: core_admin/
    python seed_dummy_agent_umrah_packages.py
"""

import os
import sys
import django
from datetime import date, timedelta

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from apps.airline_ticketing.models import AgentPackage


def run():
    today = date.today()

    packages = [
        # Package A: Air Arabia Economy Saver
        dict(
            title="14-Day Economy Umrah Package (Air Arabia via Sharjah)",
            defaults=dict(
                package_type='umrah',
                description=(
                    "Affordable 14-Day Umrah group package flying Air Arabia via Sharjah. "
                    "3-Star clean hotels with shuttle bus service to Haram. "
                    "Ideal for budget-conscious pilgrims."
                ),
                duration_days=14,
                agent_price=115000.00,
                adult_price=115000.00,
                child_price=98000.00,
                infant_price=30000.00,
                price_sharing=105000.00,
                price_quad=115000.00,
                price_triple=128000.00,
                price_double=148000.00,
                departure_date=today + timedelta(days=12),
                return_date=today + timedelta(days=26),
                makkah_hotel_name="Al Kiswah Towers Makkah",
                makkah_hotel_distance="850m (Shuttle Service)",
                makkah_nights=8,
                madinah_hotel_name="Moon Light Hotel Madinah",
                madinah_hotel_distance="400m from Haram",
                madinah_nights=6,
                flight_name="Air Arabia",
                flight_route_type="via",
                flight_route="LHE - SHJ - JED - MED - SHJ - LHE",
                baggage_detail="20 KG Check-in + 7 KG Hand Carry",
                sectors_data=[
                    {
                        'from': 'LHE (Lahore)',
                        'to': 'SHJ (Sharjah)',
                        'flight_no': 'G9-207',
                        'dep_time': '04:45 AM',
                        'arr_time': '07:00 AM',
                        'dep_date': str(today + timedelta(days=12)),
                        'arr_date': str(today + timedelta(days=12)),
                        'baggage': '20 KG Check-in',
                    },
                    {
                        'from': 'SHJ (Sharjah)',
                        'to': 'JED (Jeddah)',
                        'flight_no': 'G9-515',
                        'dep_time': '10:30 AM',
                        'arr_time': '12:15 PM',
                        'dep_date': str(today + timedelta(days=12)),
                        'arr_date': str(today + timedelta(days=12)),
                        'baggage': '20 KG Check-in',
                    },
                    {
                        'from': 'MED (Madinah)',
                        'to': 'SHJ (Sharjah)',
                        'flight_no': 'G9-516',
                        'dep_time': '14:00 PM',
                        'arr_time': '17:45 PM',
                        'dep_date': str(today + timedelta(days=26)),
                        'arr_date': str(today + timedelta(days=26)),
                        'baggage': '20 KG Check-in',
                    },
                    {
                        'from': 'SHJ (Sharjah)',
                        'to': 'LHE (Lahore)',
                        'flight_no': 'G9-208',
                        'dep_time': '20:30 PM',
                        'arr_time': '23:45 PM',
                        'dep_date': str(today + timedelta(days=26)),
                        'arr_date': str(today + timedelta(days=26)),
                        'baggage': '20 KG Check-in',
                    },
                ],
                includes_meal=False,
                meal_detail="Breakfast Only",
                transport_type="Sharing Coach",
                total_seats=45,
                booked_seats=12,
                is_active=True,
            ),
        ),

        # Package B: PIA Direct VIP from Karachi
        dict(
            title="18-Day VIP Umrah Package (PIA Direct - Karachi)",
            defaults=dict(
                package_type='umrah',
                description=(
                    "Premium 18-Day Umrah package for high-end groups. Direct PIA flights from Karachi, "
                    "5-Star Zam Zam Tower hotel in Makkah (Haram-front), Full Board meals and private "
                    "luxury bus transfers. Complete Ziyarat of Makkah & Madinah."
                ),
                duration_days=18,
                agent_price=310000.00,
                adult_price=310000.00,
                child_price=265000.00,
                infant_price=85000.00,
                price_sharing=275000.00,
                price_quad=295000.00,
                price_triple=315000.00,
                price_double=360000.00,
                departure_date=today + timedelta(days=20),
                return_date=today + timedelta(days=38),
                makkah_hotel_name="Swissotel Makkah (Zam Zam Tower)",
                makkah_hotel_distance="0m from Haram (Haram-Front)",
                makkah_nights=10,
                madinah_hotel_name="Anwar Al Madinah Movenpick",
                madinah_hotel_distance="50m from Haram",
                madinah_nights=8,
                flight_name="PIA",
                flight_route_type="direct",
                flight_route="KHI - JED - MED - KHI",
                baggage_detail="30 KG Check-in + 7 KG Hand Carry",
                sectors_data=[
                    {
                        'from': 'KHI (Karachi)',
                        'to': 'JED (Jeddah)',
                        'flight_no': 'PK-740',
                        'dep_time': '22:15 PM',
                        'arr_time': '01:30 AM',
                        'dep_date': str(today + timedelta(days=20)),
                        'arr_date': str(today + timedelta(days=21)),
                        'baggage': '30 KG Check-in',
                    },
                    {
                        'from': 'MED (Madinah)',
                        'to': 'KHI (Karachi)',
                        'flight_no': 'PK-741',
                        'dep_time': '08:00 AM',
                        'arr_time': '14:30 PM',
                        'dep_date': str(today + timedelta(days=38)),
                        'arr_date': str(today + timedelta(days=38)),
                        'baggage': '30 KG Check-in',
                    },
                ],
                includes_meal=True,
                meal_detail="Full Board Buffet",
                transport_type="Private VIP GMC Bus",
                total_seats=30,
                booked_seats=7,
                is_active=True,
            ),
        ),

        # Package C: Airblue from Sialkot
        dict(
            title="12-Day Ramadan Umrah Saver (Airblue - Sialkot)",
            defaults=dict(
                package_type='umrah',
                description=(
                    "Special 12-Day Ramadan Umrah group package departing from Sialkot (SKT). "
                    "Airblue direct flight, 4-Star economy hotels close to Haram. "
                    "Limited seats — early booking recommended."
                ),
                duration_days=12,
                agent_price=155000.00,
                adult_price=155000.00,
                child_price=132000.00,
                infant_price=42000.00,
                price_sharing=142000.00,
                price_quad=155000.00,
                price_triple=170000.00,
                price_double=195000.00,
                departure_date=today + timedelta(days=7),
                return_date=today + timedelta(days=19),
                makkah_hotel_name="Ajyad Makkah Hotel",
                makkah_hotel_distance="600m from Haram",
                makkah_nights=7,
                madinah_hotel_name="Shahd Al Madinah Hotel",
                madinah_hotel_distance="200m from Haram",
                madinah_nights=5,
                flight_name="Airblue",
                flight_route_type="direct",
                flight_route="SKT - JED - MED - SKT",
                baggage_detail="25 KG Check-in + 7 KG Hand Carry",
                sectors_data=[
                    {
                        'from': 'SKT (Sialkot)',
                        'to': 'JED (Jeddah)',
                        'flight_no': 'PA-401',
                        'dep_time': '01:15 AM',
                        'arr_time': '05:00 AM',
                        'dep_date': str(today + timedelta(days=7)),
                        'arr_date': str(today + timedelta(days=7)),
                        'baggage': '25 KG Check-in',
                    },
                    {
                        'from': 'MED (Madinah)',
                        'to': 'SKT (Sialkot)',
                        'flight_no': 'PA-402',
                        'dep_time': '16:30 PM',
                        'arr_time': '22:00 PM',
                        'dep_date': str(today + timedelta(days=19)),
                        'arr_date': str(today + timedelta(days=19)),
                        'baggage': '25 KG Check-in',
                    },
                ],
                includes_meal=False,
                meal_detail="Room Only",
                transport_type="Sharing Bus with Guide",
                total_seats=38,
                booked_seats=22,
                is_active=True,
            ),
        ),
    ]

    print("=" * 65)
    print("  Seeding dummy Umrah packages for Agent Dashboard...")
    print("=" * 65)

    for pkg_def in packages:
        title = pkg_def['title']
        obj, created = AgentPackage.objects.update_or_create(
            title=title,
            defaults=pkg_def['defaults'],
        )
        tag = "CREATED" if created else "UPDATED"
        print("  [%s]  %s" % (tag, obj.title))
        price_s = float(obj.price_sharing or 0)
        price_d = float(obj.price_double or 0)
        avail = obj.available_seats
        total = obj.total_seats
        print("          Price range: PKR %s - %s | Seats: %s/%s" % (
            "{:,.0f}".format(price_s),
            "{:,.0f}".format(price_d),
            avail, total
        ))

    print()
    count = AgentPackage.objects.filter(package_type='umrah', is_active=True).count()
    print("  Done. Total active Umrah packages in DB: %s" % count)
    print("=" * 65)


if __name__ == '__main__':
    run()
