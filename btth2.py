sum_revenue = 0
day_target = 0
day = 7
for i in range(1,day+1):
    revenue = int(input(f"Nhập doanh thu Ngày {i}: "))
    sum_revenue += revenue

    if revenue >= 5000000:
        day_target += 1

revenue_avg = sum_revenue / day

print("\n--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
print(f"Tổng doanh thu cả tuần: {sum_revenue} VND")
print(f"Doanh thu trung bình mỗi ngày: {int(revenue_avg)} VND")
print(f"Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): {day_target} ngày")
