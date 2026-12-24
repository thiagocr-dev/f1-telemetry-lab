import tif1
import matplotlib.pyplot as plt
from pathlib import Path


def main():
    print("Descargando clasificación del GP de Japón 2025...")

    session = tif1.get_session(
        2025,
        "Japanese Grand Prix",
        "Qualifying"
    )

    print("Descargando telemetría de Verstappen y Norris...")

    telemetry = session.get_fastest_laps_tels(
        by_driver=True,
        drivers=["VER", "NOR"]
    )

    # Separar los datos de cada piloto
    verstappen = telemetry[telemetry["Driver"] == "VER"]
    norris = telemetry[telemetry["Driver"] == "NOR"]

    # Crear gráfico
    plt.figure(figsize=(14, 7))

    plt.plot(
        verstappen["Distance"],
        verstappen["Speed"],
        label="Verstappen",
        linewidth=2
    )

    plt.plot(
        norris["Distance"],
        norris["Speed"],
        label="Norris",
        linewidth=2
    )

    plt.title(
        "Verstappen vs Norris - Japanese GP 2025 Qualifying",
        fontsize=14
    )

    plt.xlabel("Distancia (metros)")
    plt.ylabel("Velocidad (km/h)")

    plt.legend()
    plt.grid(True, alpha=0.3)

    # Guardar gráfico
    output_dir = Path("data")
    output_dir.mkdir(exist_ok=True)

    output_path = output_dir / "speed_comparison.png"

    plt.savefig(output_path, dpi=300, bbox_inches="tight")

    print(f"\nGráfico guardado en: {output_path}")

    plt.show()


if __name__ == "__main__":
    main()