# electric_bill.py

kw_hours = int(input("Enter the KW hours used: "))

rate1 = 7.633
rate2 = 9.259


if (kw_hours <= 1000):

    total_cents = kw_hours * rate1
else:

    first_part = 1000 * rate1
    remaining_part = (kw_hours - 1000) * rate2
    total_cents = first_part + remaining_part


total_dollars = total_cents / 100


print("Amount owed is $", total_dollars)