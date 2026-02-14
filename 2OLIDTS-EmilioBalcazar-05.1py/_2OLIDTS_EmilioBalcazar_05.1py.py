def mostrar_vector(aves, titulo):
    """Muestra el contenido del vector de aves."""
    print(f"\n{titulo} (Cantidad: {len(aves)})")
    print("Contenido: ", end="")
    if not aves:
        print("[Vacio]")
    else:
        for ave in aves:
            print(f"{ave} | ", end="")
    print()


def agregar_aves(aves, nuevas):
    """Agrega nuevas aves a la lista."""
    for ave in nuevas:
        aves.append(ave)
        print(f"  + Agregada: {ave}")


def eliminar_aves(aves, cant):
    """Elimina aves desde el final de la lista."""
    for i in range(cant):
        if not aves:
            break
        ave_eliminada = aves.pop()
        print(f"  - Eliminada: {ave_eliminada}")


def main():
    """Función principal - Sistema de Gestión de Aves."""
    aves = ["Loro gris", "Paloma de diamante", "Coctel"]

    print("\n==== SISTEMA DE GESTION DE AVES ====")

    # Estado inicial
    mostrar_vector(aves, "ESTADO INICIAL")

    # Agregar aves
    print("\n--- AGREGANDO AVES ---")
    nuevas = ["Mayna", "Periquitos", "Cacatua"]
    agregar_aves(aves, nuevas)
    mostrar_vector(aves, "DESPUES DE AGREGAR")

    # Eliminar aves
    print("\n--- ELIMINANDO AVES ---")
    eliminar_aves(aves, 2)
    mostrar_vector(aves, "DESPUES DE ELIMINAR")

    print("\n====== FIN DEL PROGRAMA ======\n")


if __name__ == "__main__":
    main()