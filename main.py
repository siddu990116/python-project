def convert_time(total_days):
    if total_days <= 0:
        return 0, 0, 0, 0

    years = total_days // 365
    remainder = total_days % 365

    months = int(remainder // 30.44)
    remainder = round(remainder % 30.44)

    weeks = remainder // 7
    days = remainder % 7

    return years, months, weeks, days


# ---- Run ----
days_input = int(input("Enter days: "))

y, m, w, d = convert_time(days_input)

print(f"\nYears : {y}")
print(f"Months: {m}")
print(f"Weeks : {w}")
print(f"Days  : {d}")
