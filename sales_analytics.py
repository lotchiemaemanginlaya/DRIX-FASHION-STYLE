import csv
import json
import urllib.request
from datetime import datetime

DATABASE_URL = "https://drix-fashion-style-default-rtdb.asia-southeast1.firebasedatabase.app"

def fetch_node(node_name):
    """Kuhaon ang live data gikan sa Firebase Realtime Database."""
    url = f"{DATABASE_URL}/{node_name}.json"
    try:
        with urllib.request.urlopen(url, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))
            return data if data else {}
    except Exception as e:
        print(f"[Error] Dili ma-access ang '{node_name}': {e}")
        return {}

def show_summary():
    users = fetch_node("users")
    products = fetch_node("products")
    appointments = fetch_node("appointments")
    bag_holds = fetch_node("bagHolds")

    print("=" * 55)
    print("   DRIX FASHION STYLE — LIVE DATABASE ADMIN REPORT")
    print("   Showroom: Lapu-Lapu City")
    print("=" * 55)
    print(f"Total Registered Users   : {len(users)}")
    print(f"Total Catalog Products   : {len(products)}")
    print(f"Total Fitting Bookings   : {len(appointments)}")
    print(f"Total Bag Hold Requests  : {len(bag_holds)}")
    print("-" * 55)

    # Ipakita ang mga Bag Holds
    print("\n[ BAG HOLD RESERVATIONS ]")
    if not bag_holds:
        print("  Walay bag hold reservations pa.")
    else:
        for _, hold in bag_holds.items():
            ref_code = hold.get("refCode", "N/A")
            member = hold.get("member", "guest")
            subtotal = hold.get("subtotal", 0)
            items = hold.get("items", [])
            item_list = ", ".join(
                f"{i.get('name')} ({i.get('size')}) x{i.get('qty')}" for i in items
            )
            print(f"  • {ref_code} | Client: {member} | Total: PHP {subtotal:,}")
            print(f"    Items: {item_list}")

    # Ipakita ang mga Fitting Appointments
    print("\n[ FITTING APPOINTMENTS ]")
    if not appointments:
        print("  Walay fitting appointments pa.")
    else:
        for _, appt in appointments.items():
            print(
                f"  • {appt.get('date')} @ {appt.get('time')} — "
                f"{appt.get('clientName')} | {appt.get('garment')} (Size: {appt.get('size')})"
            )

    return appointments

def export_appointments_csv(appointments):
    """I-export ang fitting schedules ngadto sa CSV file para sa showroom staff."""
    if not appointments:
        print("\nWalay ma-export nga appointments.")
        return

    filename = f"drix_appointments_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    with open(filename, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Client Name", "Email", "Garment", "Size", "Date", "Time"])
        for _, appt in appointments.items():
            writer.writerow([
                appt.get("clientName", ""),
                appt.get("email", ""),
                appt.get("garment", ""),
                appt.get("size", ""),
                appt.get("date", ""),
                appt.get("time", ""),
            ])
    print(f"\n[OK] Na-export na ang appointments sa file: {filename}")

if __name__ == "__main__":
    appts = show_summary()
    export_appointments_csv(appts)