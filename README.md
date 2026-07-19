# Hospital Health Insurance Eligibility System

## 📌 Project Overview

The **Hospital Health Insurance Eligibility System** is a Python-based application that automates the insurance eligibility process for hospital patients. It evaluates a patient's insurance details and treatment cost to determine whether they qualify for cashless treatment, require additional insurance approval, or need to pay for treatment themselves.

The project is developed using Python **if-elif-else** statements as part of a programming assignment.

---

## 🎯 Objective

The objective of this application is to:

* Automate the hospital insurance approval process.
* Reduce manual verification of patient insurance details.
* Determine eligibility for cashless treatment.
* Apply senior citizen benefits where applicable.

---

## 🛠 Technologies Used

* Python 3
* Git
* GitHub
* Visual Studio Code

---

## 📥 Inputs

The application accepts the following information from the user:

* Patient Name
* Patient Age
* Insurance Status (Yes/No)
* Policy Status (Active/Expired)
* Estimated Treatment Cost (₹)
* Emergency Patient Status (Yes/No) *(Additional Enhancement)*

---

## 📤 Output

The system displays:

* Patient Name
* Insurance Status
* Approval Status
* Final Decision
* Senior Citizen Benefit (if applicable)
* Emergency Patient Priority (if applicable)

---

## 📋 Business Rules

### ✅ Rule 1 – Cashless Treatment Approved

**Condition:**

* Insurance Status = Yes
* Policy Status = Active
* Treatment Cost ≤ ₹5,00,000

**Decision:**

* Insurance Status: Approved
* Patient is eligible for Cashless Treatment.

---

### ⏳ Rule 2 – Insurance Approval Required

**Condition:**

* Insurance Status = Yes
* Policy Status = Active
* Treatment Cost > ₹5,00,000 and ≤ ₹10,00,000

**Decision:**

* Insurance Status: Pending Approval
* Additional approval from the insurance company is required.

---

### ❌ Rule 3 – Insurance Rejected

**Condition:**

* Insurance Status = Yes
* Policy Status = Expired

**Decision:**

* Insurance Status: Rejected
* Cashless treatment is not available.

---

### 💳 Rule 4 – Self Payment

**Condition:**

* Insurance Status = No

**Decision:**

* Insurance Status: Not Available
* Patient must pay the treatment cost.

---

### ⚠️ Rule 5 – Invalid Input

If none of the above conditions are satisfied:

**Decision:**

* Invalid patient information entered.

---

## 🔄 Change Request

If:

* Patient Age ≥ 65 years
* Insurance Status is **Approved**

The system additionally displays:

* Senior Citizen Benefit Applied
* 5% Discount on Hospital Service Charges

---

## ✨ Additional Enhancement

An extra business rule has been added for emergency cases.

If the patient is marked as an **Emergency Patient**, the application displays:

* Emergency Priority
* Immediate medical attention required.

---

## ✨ Features

* Console-based Python application
* Uses only `if`, `elif`, and `else`
* Automates insurance eligibility checks
* Senior citizen benefit support
* Emergency patient priority enhancement
* Easy-to-read report format

---

## ▶️ How to Run

1. Clone the repository:

```bash
git clone <repository-url>
```

2. Navigate to the project folder:

```bash
cd Hospital-Health-Insurance-Eligibility-System
```

3. Run the application:

```bash
python hospital_health_insurance.py
```

---

## 📂 Project Structure

```text
Hospital-Health-Insurance-Eligibility-System/
│
├── hospital_health_insurance.py
├── README.md
└── .gitignore (optional)
```

---

## 🚀 Future Enhancements

* Input validation for invalid entries.
* Store patient records in a database.
* Generate printable insurance reports.
* Develop a graphical user interface (GUI).
* Export reports to Excel or PDF.

---

## 👩‍💻 Author

**Cheshta Garg**

---

## 📜 License

This project is created for educational and learning purposes.
