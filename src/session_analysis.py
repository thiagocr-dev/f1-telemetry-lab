import tif1
import matplotlib.pyplot as plt
import numpy as np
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
    verstappen = telemetry[
        telemetry["Driver"] == "VER"
    ].sort_values("Distance")

    norris = telemetry[
        telemetry["Driver"] == "NOR"
    ].sort_values("Distance")

    # Preparar datos para la comparación
    verstappen = verstappen.drop_duplicates("Distance")
    norris = norris.drop_duplicates("Distance")

    # Distancia común entre ambos pilotos
    common_distance = np.linspace(
        max(verstappen["Distance"].min(), norris["Distance"].min()),
        min(verstappen["Distance"].max(), norris["Distance"].max()),
        1000
    )

    # Interpolar velocidades
    ver_speed = np.interp(
        common_distance,
        verstappen["Distance"],
        verstappen["Speed"]
    )

    nor_speed = np.interp(
        common_distance,
        norris["Distance"],
        norris["Speed"]
    )

    # Diferencia: positivo = Verstappen más rápido
    speed_difference = ver_speed - nor_speed

    # Crear carpeta de resultados
    output_dir = Path("data")
    output_dir.mkdir(exist_ok=True)

    # Gráfico 1: velocidad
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

    plt.title("Verstappen vs Norris - Speed Comparison")
    plt.xlabel("Distancia (metros)")
    plt.ylabel("Velocidad (km/h)")
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.savefig(
        output_dir / "speed_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    # Gráfico 2: diferencia de velocidad
    plt.figure(figsize=(14, 7))

    plt.plot(
        common_distance,
        speed_difference,
        label="Diferencia de velocidad (VER - NOR)",
        linewidth=1.5
    )

    plt.axhline(0, color="black", linewidth=1)

    plt.fill_between(
        common_distance,
        speed_difference,
        0,
        where=speed_difference >= 0,
        alpha=0.2,
        label="Ventaja de Verstappen"
    )

    plt.fill_between(
        common_distance,
        speed_difference,
        0,
        where=speed_difference < 0,
        alpha=0.2,
        label="Ventaja de Norris"
    )

    plt.title("Speed Difference - Verstappen vs Norris")
    plt.xlabel("Distancia (metros)")
    plt.ylabel("Diferencia de velocidad (km/h)")
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.savefig(
        output_dir / "speed_difference.png",
        dpi=300,
        bbox_inches="tight"
    )

    print("\nGráficos guardados:")
    print(output_dir / "speed_comparison.png")
    print(output_dir / "speed_difference.png")

    plt.show()


if __name__ == "__main__":
    main()