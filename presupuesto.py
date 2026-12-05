import argparse
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP


def positivo(valor):
    numero = int(valor)
    if numero < 1:
        raise argparse.ArgumentTypeError('Debe ser un entero mayor que cero.')
    return numero


def importe(valor):
    try:
        numero = Decimal(valor)
    except InvalidOperation as error:
        raise argparse.ArgumentTypeError('Ingresa un monto decimal válido.') from error
    if not numero.is_finite() or numero < 0:
        raise argparse.ArgumentTypeError('El monto debe ser mayor o igual que cero.')
    return numero


def dinero(monto):
    return str(monto.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP))


def main():
    parser = argparse.ArgumentParser(description='Calcula el presupuesto de un viaje en grupo.')
    parser.add_argument('--dias', required=True, type=positivo)
    parser.add_argument('--personas', required=True, type=positivo)
    parser.add_argument('--por-persona-dia', required=True, type=importe, help='Gasto diario de cada persona.')
    parser.add_argument('--gastos-fijos', type=importe, default=Decimal('0'), help='Gastos únicos de todo el grupo.')
    opciones = parser.parse_args()

    total = opciones.dias * opciones.personas * opciones.por_persona_dia + opciones.gastos_fijos
    print(f'Total del grupo: {dinero(total)}')
    print(f'Total por persona: {dinero(total / opciones.personas)}')


if __name__ == '__main__':
    main()
