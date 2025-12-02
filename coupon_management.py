import datetime

class Coupon:
    def __init__(self, code, discount, expiry_date):
        self.code = code
        self.discount = discount
        self.expiry_date = expiry_date
        self.is_redeemed = False
        self.assigned_to = None

    def is_expired(self):
        return datetime.date.today() > self.expiry_date

    def redeem(self):
        if self.is_expired():
            return False, "Coupon expired."
        if self.is_redeemed:
            return False, "Coupon already redeemed."
        self.is_redeemed = True
        return True, f"Coupon {self.code} redeemed for {self.discount}% discount."

class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.coupons = []

    def assign_coupon(self, coupon):
        coupon.assigned_to = self.user_id
        self.coupons.append(coupon)

    def redeem_coupon(self, code):
        for coupon in self.coupons:
            if coupon.code == code:
                success, msg = coupon.redeem()
                return msg
        return "Coupon not found."

class CouponManager:
    def __init__(self):
        self.coupons = []
        self.users = []

    def create_coupon(self, code, discount, expiry_date):
        coupon = Coupon(code, discount, expiry_date)
        self.coupons.append(coupon)
        return coupon

    def register_user(self, user_id, name):
        user = User(user_id, name)
        self.users.append(user)
        return user

    def assign_coupon_to_user(self, code, user_id):
        coupon = next((c for c in self.coupons if c.code == code and c.assigned_to is None), None)
        user = next((u for u in self.users if u.user_id == user_id), None)
        if coupon and user:
            user.assign_coupon(coupon)
            return f"Coupon {code} assigned to {user.name}."
        return "Coupon or user not found, or coupon already assigned."

    def redeem_coupon(self, user_id, code):
        user = next((u for u in self.users if u.user_id == user_id), None)
        if user:
            return user.redeem_coupon(code)
        return "User not found."

    def report(self):
        print("\n--- Coupon Report ---")
        for coupon in self.coupons:
            status = "Expired" if coupon.is_expired() else ("Redeemed" if coupon.is_redeemed else "Available")
            assigned = coupon.assigned_to if coupon.assigned_to else "Unassigned"
            print(f"Code: {coupon.code}, Discount: {coupon.discount}%, Expiry: {coupon.expiry_date}, Status: {status}, Assigned to: {assigned}")
        print("---------------------\n")

# Demo usage
if __name__ == "__main__":
    manager = CouponManager()
    # Create coupons
    c1 = manager.create_coupon("SAVE10", 10, datetime.date(2025, 12, 31))
    c2 = manager.create_coupon("OFF20", 20, datetime.date(2025, 11, 30))
    c3 = manager.create_coupon("WELCOME5", 5, datetime.date(2025, 12, 15))
    # Register users
    u1 = manager.register_user("U001", "Alice")
    u2 = manager.register_user("U002", "Bob")
    # Assign coupons
    print(manager.assign_coupon_to_user("SAVE10", "U001"))
    print(manager.assign_coupon_to_user("OFF20", "U002"))
    print(manager.assign_coupon_to_user("WELCOME5", "U001"))
    # Redeem coupons
    print(manager.redeem_coupon("U001", "SAVE10"))
    print(manager.redeem_coupon("U002", "OFF20"))
    print(manager.redeem_coupon("U001", "OFF20"))  # Should fail
    print(manager.redeem_coupon("U001", "WELCOME5"))
    # Report
    manager.report()
