'''
6. E-commerce Discount and Shipping Engine
Input:
•	cart value
•	customer type
•	coupon code
•	membership status
Rules:
•	Premium members get free shipping
•	Cart above ₹5000 gets 20% discount
•	Cart above ₹2000 gets 10% discount
•	Coupon applies only if valid
•	Final payable amount should be displayed

'''

cart_value = float(input("Enter cart value: "))
customer_type = input("Enter customer type (Regular/Premium): ").strip().lower()
coupon_code = input("Enter coupon code (if any): ").strip().lower()
membership_status = input("Enter membership status (Member/Non-Member): ").strip().lower()

if customer_type == "premium" and membership_status == "member":
    shipping_fee = 0
    discount = 0
elif cart_value > 5000:
    discount = cart_value * 0.20
    shipping_fee = 50  # Assuming a shipping fee of ₹50 for non-premium members
elif cart_value > 2000:
    discount = cart_value * 0.10
    shipping_fee = 50  # Assuming a shipping fee of ₹50 for non-premium members
if coupon_code == "validcoupon":
    discount += cart_value * 0.15  # Assuming 15% discount for valid coupon

print(f"Final payable amount: {cart_value - discount + shipping_fee}")
