import tif1


def main():
    print("Descargando clasificación del GP de Japón 2025...")

    session = tif1.get_session(
        2025,
        "Japanese Grand Prix",
        "Qualifying"
    )

    print("\nSesión encontrada correctamente.")

    print("\nResultados:")
    print(session.results[
        ["Abbreviation", "Position", "Time"]
    ])


if __name__ == "__main__":
    main()