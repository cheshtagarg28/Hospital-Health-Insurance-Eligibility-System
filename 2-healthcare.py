# Hospital Health Insurance Eligibility System

patient_name = input("Enter Patient Name: ")
age = int(input("Enter Patient Age: "))
insurance_status = input("Enter Insurance Status (Yes/No): ").strip().lower()
policy_status = input("Enter Policy Status (Active/Expired): ").strip().lower()
treatment_cost = float(input("Enter Estimated Treatment Cost (₹): "))


emergency = input("Is the patient an Emergency Case? (Yes/No): ").strip().lower()

print("\n========== Hospital Insurance Report ==========")
print("Patient Name :", patient_name)

if insurance_status == "yes" and policy_status == "active" and treatment_cost <= 500000:
    print("Insurance Status : Approved")
    print("Approval Status  : Cashless Treatment Approved")
    print("Decision         : Patient is eligible for Cashless Treatment.")

  
    if age >= 65:
        print("Senior Citizen Benefit Applied")
        print("5% Discount on Hospital Service Charges")

elif insurance_status == "yes" and policy_status == "active" and 500000 < treatment_cost <= 1000000:
    print("Insurance Status : Pending Approval")
    print("Approval Status  : Awaiting Insurance Approval")
    print("Decision         : Additional approval from the insurance company is required.")

elif insurance_status == "yes" and policy_status == "expired":
    print("Insurance Status : Rejected")
    print("Approval Status  : Insurance Expired")
    print("Decision         : Insurance policy has expired. Cashless treatment is not available.")

elif insurance_status == "no":
    print("Insurance Status : Not Available")
    print("Approval Status  : Self Payment")
    print("Decision         : Patient must pay the treatment cost.")

else:
    print("Invalid patient information entered.")

if emergency == "yes":
    print("Emergency Priority : Patient will receive immediate medical attention.")

print("===============================================")