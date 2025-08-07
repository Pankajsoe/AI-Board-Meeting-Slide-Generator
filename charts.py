import matplotlib.pyplot as plt

def generate_chart(df, x_col, y_col, chart_path='chart.png'):
    plt.figure(figsize=(10, 5))
    plt.plot(df[x_col], df[y_col], marker='o')
    plt.title(f"{y_col} Over {x_col}")
    plt.xlabel(x_col)
    plt.ylabel(y_col)
    plt.grid(True)
    plt.savefig(chart_path)
    plt.close()
    return chart_path
