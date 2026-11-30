import matplotlib.pyplot as plt
from train import load_data
from predict import load_thetas

def main():
    km, price = load_data("data.csv")
    theta0, theta1 = load_thetas("thetas.json")

    x_line = [min(km), max(km)]
    y_line = [theta0 + theta1 * v for v in x_line]

    plt.scatter(km, price, label="data")
    plt.plot(x_line, y_line, color="red", label="regression line")
    plt.xlabel("mileage (km)")
    plt.ylabel("price")
    plt.title("Car price vs mileage")
    plt.legend()
    plt.show()

if __name__ == "__main__":
    main()