import pandas as pd
import matplotlib.pyplot as plt

data = pd.read_csv("synthetic_covid19_data.csv")


data = data[['continent', 'location', 'total_cases', 'total_deaths']]


def show_countries():
    print("\nCountries in dataset:")
    for country in data['location'].unique():
        print(country)


def total_global_cases():
    total = 0
    for value in data['total_cases']:
        total = total + value
    print("Total Global Cases:", total)


def country_report():
    country_name = input("Enter country name: ")

    found = False
    for i in range(len(data)):
        if data['location'][i] == country_name:
            print("\nCountry:", country_name)
            print("Continent:", data['continent'][i])
            print("Total Cases:", data['total_cases'][i])
            print("Total Deaths:", data['total_deaths'][i])
            found = True
            break

    if found == False:
        print("Country not found")


# ---------- GRAPH FUNCTIONS ----------
def plot_total_cases():
    plt.figure()
    plt.bar(data['location'], data['total_cases'])
    plt.xlabel("Country")
    plt.ylabel("Total Cases")
    plt.title("Total COVID-19 Cases by Country")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()


def plot_total_deaths():
    plt.figure()
    plt.bar(data['location'], data['total_deaths'])
    plt.xlabel("Country")
    plt.ylabel("Total Deaths")
    plt.title("Total COVID-19 Deaths by Country")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()



while True:
    print("\n--- Global COVID-19 Analysis ---")
    print("1. Show all countries")
    print("2. Show total global cases")
    print("3. Country wise report")
    print("4. Graph: Total cases by country")
    print("5. Graph: Total deaths by country")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        show_countries()
    elif choice == "2":
        total_global_cases()
    elif choice == "3":
        country_report()
    elif choice == "4":
        plot_total_cases()
    elif choice == "5":
        plot_total_deaths()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice")
