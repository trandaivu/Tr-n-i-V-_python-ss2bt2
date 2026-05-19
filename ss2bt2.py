#Code dùng sai toán tử or:
#if donor_age >= 18 or donor_weight >= 50:
#or chỉ cần 1 điều kiện đúng là hệ thống cho phép.
#Bài này phải dùng and.
#and = tất cả điều kiện phải đúng
#or = chỉ cần 1 điều kiện đúng

#=> Bài này phải dùng and.

donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE - Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE")

    if donor_age < 18:
        print("- Reason: Donor is under 18.")

    if donor_weight < 50:
        print("- Reason: Donor weight is below 50kg.")