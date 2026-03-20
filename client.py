import sys
import requests

url = "http://127.0.0.1:8000"
VALID_TYPES = ["bw", "colored", "photo"]

def create_order(name, pages, p_type):
    if p_type not in VALID_TYPES:
        print("Invalid Order!")
        print(f"You typed '{p_type}', but our system only accepts: {', '.join(VALID_TYPES)}")
        return  
    
    payload = {"customer_name": name, "pages": int(pages), "printing_type": p_type}
    response = requests.post(f"{url}/api/orders/", json=payload)
    
    print("Create Order")
    if response.status_code in [200, 201]:
        print("▣ Order Created!")
        o = response.json()
        print(f"ID: {o.get('id', 'N/A')}\nName: {o.get('customer_name', 'Unknown')}\nPages: {o.get('pages', 0)}\nType: {o.get('printing_type', 'Unknown')}\nTotal Cost: {o.get('total_cost', 0.0)}")
    else:
        print("Failed to add order.\n", response.text)

def get_all_orders():
    response = requests.get(f"{url}/api/orders/")
    print("All Orders")
    if response.status_code == 200:
        orders = response.json()
        if not orders:
            print("No orders found in the system.")
            return
        for o in orders:
            print(f"ID: {o.get('id', 'N/A')} | Name: {o.get('customer_name', 'Unknown')} | Pages: {o.get('pages', 0)} | Type: {o.get('printing_type', 'Unknown')} | Total Cost: {o.get('total_cost', 0.0)}")
    else:
        print("Failed to retrieve orders. Status code:", response.status_code)

def delete_order(order_id):
    response = requests.delete(f"{url}/api/orders/{order_id}")
    if response.status_code == 200:
        print(f"{response.json().get('message')}")
    else:
        print(f"Failed to delete: {response.json().get('detail', 'Unknown error')}")


def search_customer(name):
    response = requests.get(f"{url}/api/orders/customer/{name}")
    print(f"Orders for Customer: {name}")
    if response.status_code == 200:
        orders = response.json()
        if not orders:
            print("No orders found for this customer.")
            return
        for o in orders:
            print(f"ID: {o.get('id', 'N/A')} | Pages: {o.get('pages', 0)} | Type: {o.get('printing_type', 'Unknown')} | Total Cost: {o.get('total_cost', 0.0)}")
    else:
        print("Failed to search. Status code:", response.status_code)

def get_revenue():
    response = requests.get(f"{url}/api/orders/stats/total-revenue")
    if response.status_code == 200:
        data = response.json()
        print("Revenue Report")
        print(f"Total Earnings: ₱{data.get('total_revenue', 0.0)}")
    else:
        print("Failed to get revenue. Status code:", response.status_code)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        
        if cmd == "order" and len(sys.argv) == 5:
            create_order(sys.argv[2], sys.argv[3], sys.argv[4])
        elif cmd == "view":
            get_all_orders()
        elif cmd == "delete" and len(sys.argv) == 3:
            delete_order(sys.argv[2])
        elif cmd == "search" and len(sys.argv) == 3:
            search_customer(sys.argv[2])
        elif cmd == "revenue":
            get_revenue()
        else:
            print("Invalid command or missing arguments. Try:")
            print("  python client.py order <name> <pages> <type>  - Create an order")
            print("  python client.py view                         - View all orders")
            print("  python client.py delete <id>                  - Delete an order")
            print("  python client.py search <name>                - Find customer orders")
            print("  python client.py revenue                      - Show total earnings")