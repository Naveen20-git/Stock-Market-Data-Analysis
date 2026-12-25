import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [100, 200, 300, 400, 500]
plt.plot(x, y, marker="o")
plt.title("Sample stock price data")
plt.xlabel("Days")
plt.ylabel("Stock Price(INR)")
plt.show()