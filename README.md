# Palíndromos con testing en Python

Programa `charfun.py` que indica si una frase es palíndroma, con pruebas unitarias (`unittest`).

## Estructura
- `src/charfun.py`: función `esPalindromo()` y bucle interactivo `main()`.
- `tests/test_charfun.py`: pruebas unitarias.

## Uso
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python -m src.charfun          # ejecutar el programa
python -m unittest discover -v # ejecutar los tests
```
