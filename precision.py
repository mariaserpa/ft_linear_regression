from train import load_data
from predict import load_thetas, estimate_price

def main():
    km, price = load_data("data.csv")
    theta0, theta1 = load_thetas("thetas.json")
    m = len(km)

    predictions = [estimate_price(k, theta0, theta1) for k in km]
    errors = [predictions[i] - price[i] for i in range(m)]

    mse = sum(e ** 2 for e in errors) / m
    rmse = mse ** 0.5
    mae = sum(abs(e) for e in errors) / m

    mean_price = sum(price) / m
    ss_res = sum(e ** 2 for e in errors)
    ss_tot = sum((p - mean_price) ** 2 for p in price)
    r2 = 1 - ss_res / ss_tot

    print(f"MSE  : {mse:.2f}")
    print(f"RMSE : {rmse:.2f}")
    print(f"MAE  : {mae:.2f}")
    print(f"R^2  : {r2:.4f}")

if __name__ == "__main__":
    main()