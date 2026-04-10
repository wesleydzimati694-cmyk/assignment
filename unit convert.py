def convert_to_zwg(amaount, currancy):
    exchange_rates = {'usd': 322., #1 usd = 322.5 zwg
                      'zar': 17.5, #1  zar = 17.5  zwg
                      'gbp': 410.2,#1 gbp = 410.2 zwg
    }

    if currancy.upper() in exchange_rates:
        return amaount * exchange_rates[currancy.upper ()]
    else: 
        return "unsurpoted currancy"
    
    def main():
        print("currency convert to zwg")
        while true:
            amaount = float(input("enter amaount: "))
            currency = input("enter currency(usd,zar,gbp):")
            result = convert_to_zwg(amaount, currency)
            if stance(result, str):
                print(results)
            else:
                print(f"{amount} {currency.upper()} = {results} zwg")
            cont = input ("continue? (y/n):")
            if cont. lower() != 'y':
                break
    if_name_=="_main_"
    main()
