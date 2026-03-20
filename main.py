from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

PRICES = {
    "bw": 2.00,
    "colored": 5.00,
    "photo": 20.00
}

class OrderCreate(BaseModel):
    customer_name: str
    printing_type: str
    pages: int

class Order(BaseModel):
    id: int
    customer_name: str
    printing_type: str 
    pages: int
    total_cost: float

orders: List[Order] = []

@app.post("/api/orders/", response_model=Order)
def create_order(order: OrderCreate): 
    if order.printing_type not in PRICES:
        raise HTTPException(status_code=400, detail="Invalid printing type.")
    if order.pages <= 0:
        raise HTTPException(status_code=400, detail="Pages must be positive.")
    
    total_cost = PRICES[order.printing_type] * order.pages
    new_id = len(orders) + 1
    
    new_order = Order(
        id=new_id,
        customer_name=order.customer_name,
        printing_type=order.printing_type,
        pages=order.pages,
        total_cost=total_cost
    )
    orders.append(new_order)
    return new_order

@app.get("/api/orders/", response_model=List[Order])
def get_orders():
    return orders

@app.get("/api/orders/{order_id}", response_model=Order)
def get_order(order_id: int):
    for o in orders:
        if o.id == order_id:
            return o
    raise HTTPException(status_code=404, detail="Order not found.")

@app.delete("/api/orders/{order_id}")
def delete_order(order_id: int):
    for i, o in enumerate(orders):
        if o.id == order_id:
            orders.pop(i) 
            return {"message": f"Order {order_id} has been deleted."}
    raise HTTPException(status_code=404, detail="Order not found.")

@app.get("/api/orders/customer/{customer_name}", response_model=List[Order])
def get_orders_by_customer(customer_name: str):

    customer_orders = [o for o in orders if o.customer_name.lower() == customer_name.lower()]
    return customer_orders

@app.get("/api/orders/stats/total-revenue")
def get_total_revenue():
    total = sum(o.total_cost for o in orders)
    return {"total_revenue": total}