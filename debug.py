from customer import Customer
from Coffee import Coffee
from order import Order

# Example usage
Order.all = [] 

c_alice = Customer("Alice")
c_bob = Customer("Bob")
k_espresso = Coffee("Espresso")
k_latte = Coffee("Latte")

c_alice.create_order(k_espresso, 2.50)
c_alice.create_order(k_latte, 4.00)
c_alice.create_order(k_espresso, 2.75) 
c_bob.create_order(k_latte, 3.50)
c_bob.create_order(k_latte, 3.75)

# Example output checks
# print(f"Alice's unique coffees: {[c.name for c in c_alice.coffees()]}")
# print(f"Latte's average price: {k_latte.average_price():.2f}")
# print(f"Most Aficionado for Latte: {Customer.most_aficionado(k_latte).name}")