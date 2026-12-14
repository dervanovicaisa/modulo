# Modular Arithmetic Calculator

A Flask application for modular addition, subtraction and multiplication,
greatest common divisor (GCD), least common multiple (LCM), Euler's totient
function, modular inverses, linear congruences and Bézout's identity.

## Run locally

Python 3.10 or later is required.

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m flask --app app run --debug
```

Then open <http://127.0.0.1:5000>.

## Tests

```powershell
python -m unittest discover -s tests -v
```

## Deployment

The application is WSGI compatible. On a Linux platform that supports a
Procfile, install `requirements.txt`; the command in `Procfile` starts
Gunicorn using the platform-provided `PORT`.

## Input limits

Fields accept integers of up to 256 digits. Euler's totient function is limited
to values from 1 to 1,000,000,000,000 to keep calculation times predictable.

## License

This project is available under the MIT license. See [LICENSE](./LICENSE).