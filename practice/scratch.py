

loans = [
    {"id": "L001", "product": "mortgage", "balance": 250000.0, "status": "active"},
    {"id": "L002", "product": "card", "balance": 50000, "status": "inactive"},
    {"id": "L003", "product": "Linecredit", "balance": 100000, "status": "active"},
    {"id": "L004", "product": "mortgage", "balance": 150000, "status": "active"},
    {"id": "L005", "product": "card", "balance": 2000, "status": "inactive"},
]


for loan in loans:
    if loan["balance"] > 100000:
        print(f"{loan['id']}, {loan['balance']:,.2f}", "Large")
    elif loan["balance"] > 10000:
        print(f"{loan['id']}, {loan['balance']:,.2f}", "Medium")
    else:
        print(f"{loan['id']}, {loan['balance']:,.2f}", "Small")

mortgage_loans = sum(loan["balance"] for loan in loans if loan["product"] == "mortgage")
                      
print(f"Total mortgage loans: {mortgage_loans:,.2f}")