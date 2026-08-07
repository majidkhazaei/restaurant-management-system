from subsystems.inventory import Inventory
from subsystems.payment import Payment
from subsystems.kitchen import Kitchen
from subsystems.notifier import Notifier

inv = Inventory()
print(inv.check_stock("pizza", 2))  # باید True چاپ کند
inv.reduce_stock("pizza", 2)        # موجودی pizza از 5 به 3 می‌رسد
print(inv.check_stock("pizza", 4))  # باید False چاپ کند

pay = Payment()
pay.process(150.0, "credit")        # چاپ موفقیت

kitchen = Kitchen()
kitchen.cook(["pizza", "cola"])     # چاپ پخت دو غذا

notif = Notifier()
notif.send("Your order is ready!", "+989123456789")