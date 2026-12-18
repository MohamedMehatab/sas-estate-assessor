

# loan_id, product, balance, open_date and status.
def main():
    loans = [
        {"id": "L001", "product": "mortgage", "balance": 250000, "open_date": "2023-01-01", "status": "current"},
        {"id": "L002", "product": "card", "balance": 50000, "open_date": "2023-01-02", "status": "delinquent"},
        {"id": "L003", "product": "auto", "balance": 100000, "open_date": "2023-01-03", "status": "closed"},
        {"id": "L004", "product": "mortgage", "balance": 150000, "open_date": "2023-01-04", "status": "current"},
        {"id": "L005", "product": "card", "balance": 2000, "open_date": "2023-01-05", "status": "closed"},
        {"id": "L006", "product": "mortgage", "balance": 300000, "open_date": "2023-01-06", "status": "current"},
        {"id": "L007", "product": "card", "balance": 10000, "open_date": "2023-01-07", "status": "delinquent"},
        {"id": "L008", "product": "auto", "balance": 50000, "open_date": "2023-01-08", "status": "current"},
        {"id": "L009", "product": "mortgage", "balance": 200000, "open_date": "2023-01-09", "status": "closed"},
        {"id": "L010", "product": "card", "balance": 15000, "open_date": "2023-01-10", "status": "current"},
        {"id": "L011", "product": "auto", "balance": 75000, "open_date": "2023-01-11", "status": "delinquent"},
        {"id": "L012", "product": "mortgage", "balance": 400000, "open_date": "2023-01-12", "status": "current"},
        {"id": "L013", "product": "card", "balance": 25000, "open_date": "2023-01-13", "status": "closed"},
        {"id": "L014", "product": "auto", "balance": 125000, "open_date": "2023-01-14", "status": "current"},
        {"id": "L015", "product": "mortgage", "balance": 350000, "open_date": "2023-01-15", "status": "delinquent"},
        {"id": "L016", "product": "card", "balance": 30000, "open_date": "2023-01-16", "status": "current"},
        {"id": "L017", "product": "auto", "balance": 100000, "open_date": "2023-01-17", "status": "closed"},
        {"id": "L018", "product": "mortgage", "balance": 450000, "open_date": "2023-01-18", "status": "current"},
        {"id": "L019", "product": "card", "balance": 20000, "open_date": "2023-01-19", "status": "delinquent"},
        {"id": "L020", "product": "auto", "balance": None, "open_date": "2023-01-20", "status": "current"}

    ]

    for loan in loans:
        if loan["balance"] is None:
            print(f"{loan['id']}, {loan['product']}, Balance is None, {loan['open_date']}, {loan['status']}")
        else:
            print(f"{loan['id']}, {loan['product']}, {loan['balance']:,.2f}, {loan['open_date']}, {loan['status']}")

    for product in ["mortgage", "auto", "card"]:
        if any(loan["balance"] is None for loan in loans if loan["product"] == product):
            print(f"{product} :  Balance is None")
        else:
            print(f"{product} =  {total(loans, product):,.2f}")


def total(balances, product):
    return sum(loan["balance"] for loan in balances if loan["product"] == product)


if __name__ == "__main__":
    main()