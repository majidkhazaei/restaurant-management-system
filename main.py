from facade import RestaurantFacade

facade = RestaurantFacade()

# تست موفق
order = [{"item": "pizza", "quantity": 2}, {"item": "cola", "quantity": 1}]
result = facade.place_order(order, "credit", "+989123456789")
print(f"Result: {result}\n")

# تست کمبود موجودی
order2 = [{"item": "pizza", "quantity": 10}]
result2 = facade.place_order(order2, "credit", "+989123456789")
print(f"Result: {result2}\n")

# تست آیتم ناموجود
order3 = [{"item": "sushi", "quantity": 1}]
result3 = facade.place_order(order3, "credit", "+989123456789")
print(f"Result: {result3}")