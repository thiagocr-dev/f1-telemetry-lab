import fastf1
import pandas as pd
import matplotlib.pyplot as plt


def main():
    print("F1 Telemetry Lab")
    print("----------------")
    print("FastF1 instalado correctamente.")
    print(f"Versión de Pandas: {pd.__version__}")

fastf1.Cache.configure(cache_dir="data/cache")

if __name__ == "__main__":
    main()