
def main():
    loans = [
        {"id": "L001", "product": "mortgage", "balance": 250000, "status": "current"},
        {"id": "L002", "product": "card",     "balance": 4000,   "status": "delinquent"},
        {"id": "L003", "product": "auto",     "balance": 18000,  "status": "current"},
        {"id": "L004", "product": "card",     "balance": None,   "status": "delinquent"},
        {"id": "L005", "product": "auto",     "balance": 22000,  "status": "delinquent"},
    ]

    # Expected output: ['L005']
    ids = []
    for loan in loans:
        if loan["balance"] is not None and loan["status"] == "delinquent" and loan["balance"] > 10000:
            ids.append(loan["id"])
    print(f"{ids}")


    #Expected output: 2
    best = None
    for loan in loans:
        if loan["balance"] is None:
            continue
        if best is None or loan["balance"] < best["balance"]:
            best = loan
    print(f"{best['id']}, {best['balance']:,.2f}")


    #Expected output: {'current': ['L001', 'L003'], 'delinquent': ['L002', 'L004', 'L005']}


    status_dict = {}

    for loan in loans:
        if loan["status"] not in status_dict:
            status_dict[loan["status"]] = []
        status_dict[loan["status"]].append(loan["id"])
    print(f"{status_dict}")

    #Expected output: auto

    lkp_dict = {}
    for loan in loans:
        lkp_dict[loan["id"]] = loan["product"]
    print(f"{lkp_dict['L003']}")

loans = [
    {"id": "L001", "product": "mortgage", "balance": 250000, "status": "current"},
    {"id": "L002", "product": "card",     "balance": 4000,   "status": "delinquent"},
    {"id": "L003", "product": "auto",     "balance": 18000,  "status": "current"},
    {"id": "L004", "product": "card",     "balance": None,   "status": "delinquent"},
    {"id": "L005", "product": "auto",     "balance": 22000,  "status": "delinquent"},
]

# Expected output: ['L005']
ids = []
for loan in loans:
    if loan["balance"] is not None and loan["status"] == "delinquent" and loan["balance"] > 10000:
        ids.append(loan["id"])
print(f"{ids}")


#Expected output: 2
best = None
for loan in loans:
    if loan["balance"] is None:
        continue
    if best is None or loan["balance"] < best["balance"]:
        best = loan
print(f"{best['id']}, {best['balance']:,.2f}")


#Expected output: {'current': ['L001', 'L003'], 'delinquent': ['L002', 'L004', 'L005']}


status_dict = {}

for loan in loans:
    if loan["status"] not in status_dict:
        status_dict[loan["status"]] = []
    status_dict[loan["status"]].append(loan["id"])
print(f"{status_dict}")

#Expected output: auto

lkp_dict = {}
for loan in loans:
    lkp_dict[loan["id"]] = loan["product"]
print(f"{lkp_dict['L003']}")


def total_balance(loans, product):
    for loan in loans:
        if loan["product"] == product:
            if loan["balance"] is None:
                print(f"{product} :  Balance is None")
                return
            else:
                total+= loan["balance"]
                return total
        else:
            print(f"{product} :  Product not found")
            return

if __name__ == "__main__":
    main()

total_balance(loans, "auto")
total_balance(loans, "mortgage")
total_balance(loans, "card")
total_balance(loans, "boat")      # a product that doesn't exist