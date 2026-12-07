import csv
import json

def load_data(path):
	km, price = [], []
	with open(path, newline="") as f:
		for row in csv.DictReader(f):
			km.append(float(row["km"]))
			price.append(float(row["price"]))
	return km, price

def normalize(values):
	m = len(values)
	mean = sum(values) / m
	std = (sum((v - mean) ** 2 for v in values) / m) ** 0.5
	return [(v - mean) / std for v in values], mean, std

def denormalize(theta0n, theta1n, mean, std):
	theta1 = theta1n / std
	theta0 = theta0n - theta1 * mean
	return theta0, theta1

def estimate_price(x, theta0, theta1):
	return theta0 + theta1 * x

def compute_cost(x, y, theta0, theta1):
	m = len(x)
	total_squared_error = 0.0

	for i in range(m):
		prediction = estimate_price(x[i], theta0, theta1)
		error = prediction - y[i]
		total_squared_error += error ** 2

	return total_squared_error / (2 * m)

def gradient_descent(x, y, learning_rate=0.1, max_iterations=100000, tolerance=1e-9):
	m = len(x)
	theta0 = 0.0
	theta1 = 0.0

	for iteration in range(max_iterations):
		sum_errors = 0.0
		sum_errors_times_x = 0.0
		for xi, yi in zip(x, y):
			error = estimate_price(xi, theta0, theta1) - yi
			sum_errors += error
			sum_errors_times_x += error * xi

		tmp0 = learning_rate * sum_errors / m
		tmp1 = learning_rate * sum_errors_times_x / m

		theta0 -= tmp0
		theta1 -= tmp1

		if iteration % 500 == 0:
			cost = compute_cost(x, y, theta0, theta1)
			#print(f"iter {iteration:5d}  cost = {cost:.2f}")

		if abs(tmp0) < tolerance and abs(tmp1) < tolerance:
			#print(f"converged after {iteration + 1} iterations")
			break

	return theta0, theta1

def save_thetas(theta0, theta1, path="thetas.json"):
	with open(path, "w") as f:
		json.dump({"theta0": theta0, "theta1": theta1}, f)

def main():
	km, price = load_data("data.csv")
	scaled_km, lowest, highest = normalize(km)
	theta0_normalized, theta1_normalized = gradient_descent(scaled_km, price)
	#print(f"normalized thetas: theta0 = {theta0_normalized:.4f}, theta1 = {theta1_normalized:.4f}")
	theta0, theta1 = denormalize(theta0_normalized, theta1_normalized, lowest, highest)
	#print(f"final thetas:	  theta0 = {theta0:.4f}, theta1 = {theta1:.6f}")

	save_thetas(theta0, theta1)
	print("saved to thetas.json")


if __name__ == "__main__":
	main()