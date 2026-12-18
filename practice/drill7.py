

loans = [
        {"id": "L001", "product": "mortgage", "balance": 250000, "status": "current"},
        {"id": "L002", "product": "card",     "balance": 4000,   "status": "delinquent"},
        {"id": "L003", "product": "auto",     "balance": 18000,  "status": "current"},
        {"id": "L004", "product": "card",     "balance": None,   "status": "delinquent"},
        {"id": "L005", "product": "auto",     "balance": 22000,  "status": "delinquent"},
    ]

def main():
    print("Total balance for auto loans:", total_balance(loans, "auto"))
    print("Total balance for mortgage loans:", total_balance(loans, "mortgage"))
    print("Total balance for card loans:", total_balance(loans, "card"))
    print("Total balance for boat loans:", total_balance(loans, "boat"))

def total_balance(loans, product):
    total = 0
    for loan in loans:
        if loan["product"] != product:
            continue
        if loan["balance"] is None:
            print(f"{product} :  Balance is None")
            continue
        
        total+= loan["balance"]
    return total
        
if __name__ == "__main__":
    main()

