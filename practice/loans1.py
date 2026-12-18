# =====================================================================
# practice/loans.py  ·  Week 1 lab
#
# PURPOSE
#   Practise lists, dicts, loops and functions on 20 made-up loans.
#   total_balance() works out the total balance for one product.
#   count_by_status() counts how many loans have each status.
#
# RULES
#   - Work out the expected results BY HAND before running anything.
#   - Functions RETURN their results; only main() prints.
#   - No AI help writing the code. Docs and your recap deck are fine.
# =====================================================================


# ---------------------------------------------------------------------
# DATA
# TODO: paste your 20 loan records here (keep them exactly as they are).
#   - Each record has: id, product, balance, open_date, status
#   - Products: mortgage, card, auto
#   - Statuses: current, delinquent, closed
#   - At least one record has balance None (yours is L020)
#   - This list lives at the TOP of the file, not inside main(),
#     so the functions and tests can use it.
# ---------------------------------------------------------------------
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



# ---------------------------------------------------------------------
# DECISION: what happens to a None balance?
# TODO: complete this line:
#   I chose Option ___ (A = skip it, B = raise ValueError) because ___
#
# EXPECTED RESULTS: work these out by hand from your 20 records
# BEFORE you run the file.
# TODO: fill in the blanks:
#   total_balance(loans, "mortgage") -> ___
#   total_balance(loans, "card")     -> ___
#   total_balance(loans, "auto")     -> ___
#   total_balance(loans, "boat")     -> 0   (a product with no loans)
#   count_by_status(loans)           -> {___}
#     (write the dict exactly as Python would print it; keys appear in
#      the order each status FIRST appears in your list)
# ---------------------------------------------------------------------

def main():
    products = []
    for loan in loans:
        if loan["product"] not in products:
            products.append(loan["product"])
    for product in products:
        print(f"{product.capitalize()} total: ${total_balance(loans, product):,.2f}")
    print(f"Status counts: {count_by_status(loans)}")





# ---------------------------------------------------------------------
# FUNCTION 1 · total_balance(loans, product)
#   Input : loans = the list of loan dicts; product = a text, e.g. "card"
#   Output: RETURN the sum of balances for that product (a number)
#   Rules :
#     - Loans of other products are skipped.
#     - None balances are handled INSIDE this function, using the
#       option you chose above.
#     - A product with no loans returns 0, not an error and not None.
#     - No print() inside this function. (Remove the "Balance is None"
#       print from your Drill 7 version.)
# TODO: paste your Drill 7 function here and apply the rules above.
# ---------------------------------------------------------------------

def total_balance(loans, product):
    total = 0
    for loan in loans:
        if loan["product"] == product:
            if loan["balance"] is not None:
                total += loan["balance"]
    return total

# ---------------------------------------------------------------------
# FUNCTION 2 · count_by_status(loans)               <- NEW
#   Input : loans = the list of loan dicts
#   Output: RETURN a dict  {status: number of loans with that status}
#           e.g. {'current': 9, 'delinquent': 6, 'closed': 5}
#           (made-up numbers, yours will differ)
#   Rules :
#     - Count EVERY loan, including the one with a None balance.
#     - Don't type the status names in; the function must find them
#       from the data. It must still work if a new status appears.
#     - No print() inside this function.
#   Pattern: 2 (count with a dict).
# TODO: write the function.
# ---------------------------------------------------------------------

def count_by_status(loans):
    status_counts = {}
    for loan in loans:
        status = loan["status"]
        if status in status_counts:
            status_counts[status] += 1
        else:
            status_counts[status] = 1
    return status_counts


# ---------------------------------------------------------------------
# main()
#   Prints the results, one line each, in this format:
#     mortgage total: 2,100,000.00      <- format with :,.2f
#     card total: ...
#     auto total: ...
#     status counts: {...}
#   Rules :
#     - Loop over ["mortgage", "card", "auto"] and call
#       total_balance(loans, product) once per product.
#     - No None checks here; the function already handles them.
# TODO: write main().
# ---------------------------------------------------------------------


# ---------------------------------------------------------------------
# Run main() only when this file is run directly, not when imported
# (test_loans.py will import from this file next).
# ---------------------------------------------------------------------
if __name__ == "__main__":
    main()


# =====================================================================
# DONE WHEN
#   [ ] Your printed output matches your hand-written expected results
#   [ ] Option comment filled in
#   [ ] No print() inside total_balance or count_by_status
#   [ ] Committed to git after you've reviewed the diff
# =====================================================================